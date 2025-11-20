from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MessageForm
from .models import Message, MessageAttachment


def _get_reply_context(request, message_id):
    if not message_id:
        return None
    reply_msg = get_object_or_404(
        Message.objects.select_related('sender', 'recipient'), pk=message_id
    )
    if reply_msg.recipient != request.user and reply_msg.sender != request.user:
        raise PermissionDenied("شما اجازه پاسخ به این پیام را ندارید.")
    return reply_msg


@login_required
def inbox(request):
    inbox_messages = (
        Message.objects.filter(recipient=request.user)
        .select_related('sender', 'reply_to')
        .prefetch_related('attachments')
        .order_by('-created_at')
    )
    return render(request, 'Message/inbox.html', {'messages': inbox_messages})


@login_required
def message_detail(request, message_id):
    msg = get_object_or_404(
        Message.objects.select_related('sender', 'recipient', 'reply_to')
        .prefetch_related('attachments', 'replies__sender'),
        id=message_id,
    )

    if msg.recipient != request.user and msg.sender != request.user:
        return HttpResponseForbidden("شما اجازه دسترسی به این پیام را ندارید.")

    if msg.recipient == request.user and not msg.is_read:
        msg.is_read = True
        msg.save(update_fields=['is_read'])

    replies = list(
        msg.replies.select_related('sender').order_by('created_at')
    )
    return render(request, 'Message/detail.html', {'msg': msg, 'replies': replies})


@login_required
def send_message(request):
    reply_to = None
    initial = {}

    if request.method == 'POST':
        reply_to_id = request.POST.get('reply_to')
        reply_to = _get_reply_context(request, reply_to_id)
        form = MessageForm(request.POST, request.FILES, user=request.user)
    else:
        reply_to_id = request.GET.get('reply_to')
        reply_to = _get_reply_context(request, reply_to_id) if reply_to_id else None
        if reply_to:
            counterpart = (
                reply_to.sender if reply_to.recipient == request.user else reply_to.recipient
            )
            initial = {
                'recipient': counterpart.pk,
                'subject': f"پاسخ: {reply_to.subject}",
                'body': "\n\n--- متن اصلی ---\n" + reply_to.body,
            }
        form = MessageForm(user=request.user, initial=initial)

    if request.method == 'POST' and form.is_valid():
        msg = form.save(commit=False)
        msg.sender = request.user
        if reply_to:
            msg.reply_to = reply_to
        msg.save()

        for uploaded_file in request.FILES.getlist('attachments'):
            MessageAttachment.objects.create(
                message=msg,
                file=uploaded_file,
                original_name=uploaded_file.name,
            )

        messages.success(request, "پیام شما با موفقیت ارسال شد.")
        return redirect('message:inbox')

    return render(request, 'Message/send.html', {'form': form, 'reply_to': reply_to})
