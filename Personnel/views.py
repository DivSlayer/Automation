from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from Attendance.models import Attendance
from Message.models import Message


@login_required
def dashboard(request):
    today = timezone.localdate()
    attendance = (
        Attendance.objects.filter(user=request.user, date=today)
        .select_related('user')
        .first()
    )
    unread_messages = Message.objects.filter(
        recipient=request.user, is_read=False
    ).count()
    recent_messages = (
        Message.objects.filter(recipient=request.user)
        .select_related('sender')
        .order_by('-created_at')[:5]
    )

    context = {
        'personnel': request.user,
        'attendance': attendance,
        'unread_messages': unread_messages,
        'recent_messages': recent_messages,
        'now': timezone.now(),
    }
    return render(request, 'Personnel/dashboard.html', context)