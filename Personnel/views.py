from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from Attendance.models import Attendance
from Message.models import Message


@login_required
def dashboard(request):
    today = timezone.now().date()
    
    # Fetch Personnel Info
    try:
        personnel = request.user.personnel
    except AttributeError:
        personnel = None

    # Fetch Today's Attendance
    attendance = Attendance.objects.filter(user=request.user, date=today).first()

    # Fetch Unread Messages count
    unread_messages = Message.objects.filter(recipient=request.user, is_read=False).count()

    context = {
        'personnel': personnel,
        'attendance': attendance,
        'unread_messages': unread_messages,
        'now': timezone.now(),
    }
    return render(request, 'personnel/dashboard.html', context)