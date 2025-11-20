from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Message
from .forms import MessageForm

@login_required
def inbox(request):
    Messages = Message.objects.filter(recipient=request.user)
    return render(request, 'Message/inbox.html', {'messages': Messages})

@login_required
def message_detail(request, message_id):
    msg = get_object_or_404(Message, id=message_id)
    
    # Security check: User must be sender or recipient
    if msg.recipient != request.user and msg.sender != request.user:
        return HttpResponseForbidden("شما اجازه دسترسی به این پیام را ندارید.")
    
    # Mark as read if the viewer is the recipient
    if msg.recipient == request.user and not msg.is_read:
        msg.is_read = True
        msg.save()
        
    return render(request, 'Message/detail.html', {'msg': msg})

@login_required
def send_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.save()
            return redirect('message:inbox')
    else:
        form = MessageForm()
    return render(request, 'Message/send.html', {'form': form})