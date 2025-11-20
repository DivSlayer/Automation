from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required,user_passes_test
from django.utils import timezone
from .models import Attendance
def is_manager(user):
    return user.is_staff or user.is_superuser
@login_required
def clock_in(request):
    today = timezone.now().date()
    if not Attendance.objects.filter(user=request.user, date=today).exists():
        Attendance.objects.create(user=request.user, date=today, time_in=timezone.now().time())
    return redirect('personnel:dashboard')

@login_required
def clock_out(request):
    today = timezone.now().date()
    attendance = Attendance.objects.filter(user=request.user, date=today).first()
    if attendance and not attendance.time_out:
        attendance.time_out = timezone.now().time()
        attendance.save()
    return redirect('personnel:dashboard')


@login_required
def attendance_list(request):
    # Employee views their own attendance history
    history = Attendance.objects.filter(user=request.user).order_by('-date')
    return render(request, 'attendance/list.html', {'history': history})

# --- Manager View ---
@login_required
@user_passes_test(is_manager)
def manage_attendance(request):
    # Get all attendance records, newest first
    attendance_list = Attendance.objects.all().order_by('-date', '-time_in')
    return render(request, 'attendance/manage_list.html', {'attendance_list': attendance_list})