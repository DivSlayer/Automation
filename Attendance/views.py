from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import redirect, render
from django.utils import timezone

from Personnel.decorators import approval_required

from .models import Attendance


def is_manager(user):
    return user.is_staff or user.is_superuser


@login_required
@approval_required
def clock_in(request):
    today = timezone.localdate()
    if not Attendance.objects.filter(user=request.user, date=today).exists():
        Attendance.objects.create(
            user=request.user, date=today, time_in=timezone.localtime().time()
        )
    return redirect('personnel:dashboard')


@login_required
@approval_required
def clock_out(request):
    today = timezone.localdate()
    attendance = (
        Attendance.objects.filter(user=request.user, date=today)
        .select_related('user')
        .first()
    )
    if attendance and not attendance.time_out:
        attendance.time_out = timezone.localtime().time()
        attendance.save(update_fields=['time_out'])
    return redirect('personnel:dashboard')


@login_required
def attendance_list(request):
    history = (
        Attendance.objects.filter(user=request.user)
        .select_related('user')
        .order_by('-date', '-time_in')
    )
    return render(request, 'Attendance/list.html', {'history': history})


@login_required
@user_passes_test(is_manager)
def manage_attendance(request):
    attendance_list = (
        Attendance.objects.select_related('user')
        .all()
        .order_by('-date', '-time_in')
    )
    return render(request, 'Attendance/manage_list.html', {'attendance_list': attendance_list})