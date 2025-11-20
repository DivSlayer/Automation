from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import LeaveRequest
from .forms import LeaveRequestForm

# Helper: Check if user is a manager (Staff or Superuser)
def is_manager(user):
    return user.is_staff or user.is_superuser

@login_required
def leave_list(request):
    # Employee: Views their own history
    leaves = LeaveRequest.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'LeaveReq/list.html', {'leaves': leaves})

@login_required
def create_leave(request):
    # Employee: Creates a new request
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('LeaveReq:list')
    else:
        form = LeaveRequestForm()
    return render(request, 'LeaveReq/form.html', {'form': form})

# --- Management Views (Only for Staff/Managers) ---

@login_required
@user_passes_test(is_manager)
def manage_leaves(request):
    # Manager: Views all PENDING requests
    pending_leaves = LeaveRequest.objects.filter(status='pending').order_by('created_at')
    return render(request, 'LeaveReq/manage_list.html', {'leaves': pending_leaves})

@login_required
@user_passes_test(is_manager)
def approve_leave(request, leave_id):
    # Manager: Approves a request
    leave = get_object_or_404(LeaveRequest, id=leave_id)
    leave.status = 'approved'
    leave.save()
    return redirect('LeaveReq:manage_list')

@login_required
@user_passes_test(is_manager)
def reject_leave(request, leave_id):
    # Manager: Rejects a request
    leave = get_object_or_404(LeaveRequest, id=leave_id)
    leave.status = 'rejected'
    leave.save()
    return redirect('LeaveReq:manage_list')