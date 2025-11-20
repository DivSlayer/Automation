from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone

from Attendance.models import Attendance
from Message.models import Message
from Personnel.forms import (
    ForcedPasswordChangeForm,
    SelfRegistrationForm,
    StaffCreatePersonnelForm,
)
from Personnel.models import Personnel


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
        'is_restricted': not request.user.is_approved,
    }
    return render(request, 'Personnel/dashboard.html', context)


def register(request):
    if request.user.is_authenticated:
        return redirect('personnel:dashboard')

    if request.method == 'POST':
        form = SelfRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "حساب کاربری شما ایجاد شد. لطفاً تا تایید سرپرست صبر کنید.",
            )
            return redirect('login')
    else:
        form = SelfRegistrationForm()

    return render(request, 'Personnel/register_self.html', {'form': form})


def _is_staff(user):
    return user.is_staff or user.is_superuser


@login_required
@user_passes_test(_is_staff)
def create_personnel(request):
    if request.method == 'POST':
        form = StaffCreatePersonnelForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                f"کاربر {user.get_full_name() or user.username} ایجاد شد. "
                "لطفاً نام کاربری و رمز عبور موقت را در اختیار ایشان قرار دهید.",
            )
            return redirect('personnel:pending_personnel')
    else:
        form = StaffCreatePersonnelForm()
    return render(request, 'Personnel/register_staff.html', {'form': form})


@login_required
@user_passes_test(_is_staff)
def pending_personnel(request):
    pending_users = Personnel.objects.filter(is_approved=False).order_by(
        'first_name', 'last_name'
    )
    return render(
        request, 'Personnel/pending_list.html', {'pending_users': pending_users}
    )


@login_required
@user_passes_test(_is_staff)
@require_POST
def approve_personnel(request, user_id):
    user = get_object_or_404(Personnel, pk=user_id)
    if user.is_approved:
        messages.info(request, "این کاربر از قبل تایید شده است.")
    else:
        user.is_approved = True
        user.save(update_fields=['is_approved'])
        messages.success(
            request,
            f"کاربر {user.get_full_name() or user.username} با موفقیت تایید شد.",
        )
    return redirect('personnel:pending_personnel')


@login_required
def force_password_change(request):
    if not request.user.must_change_password:
        return redirect('personnel:dashboard')

    if request.method == 'POST':
        form = ForcedPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            user.must_change_password = False
            user.save(update_fields=['password', 'must_change_password'])
            update_session_auth_hash(request, user)
            messages.success(request, "رمز عبور با موفقیت تغییر کرد.")
            return redirect('personnel:dashboard')
    else:
        form = ForcedPasswordChangeForm(user=request.user)

    return render(
        request,
        'Personnel/force_password_change.html',
        {'form': form},
    )