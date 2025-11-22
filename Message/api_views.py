from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Message, MessageAttachment
from .serializers import MessageSerializer, MessageListSerializer, MessageAttachmentSerializer
from Personnel.decorators import approval_required


class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return Message.objects.filter(
            Q(sender=user) | Q(recipient=user)
        ).select_related('sender', 'recipient', 'reply_to').prefetch_related('attachments')
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    def perform_create(self, serializer):
        # Check if user is approved
        if not self.request.user.is_approved:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('لطفاً تا تایید سرپرست صبر کنید.')
        serializer.save(sender=self.request.user)
    
    @action(detail=False, methods=['get'])
    def inbox(self, request):
        """Get inbox messages"""
        messages = self.get_queryset().filter(recipient=request.user)
        page = self.paginate_queryset(messages)
        if page is not None:
            serializer = MessageListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        serializer = MessageListSerializer(messages, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def outbox(self, request):
        """Get sent messages"""
        messages = self.get_queryset().filter(sender=request.user)
        page = self.paginate_queryset(messages)
        if page is not None:
            serializer = MessageListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        serializer = MessageListSerializer(messages, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        """Get count of unread messages"""
        count = Message.objects.filter(recipient=request.user, is_read=False).count()
        return Response({'count': count})
    
    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        """Mark a message as read"""
        message = self.get_object()
        if message.recipient != request.user:
            return Response(
                {'error': 'شما اجازه خواندن این پیام را ندارید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        message.is_read = True
        message.save()
        return Response({'message': 'پیام به عنوان خوانده شده علامت‌گذاری شد.'})
    
    @action(detail=True, methods=['get'])
    def replies(self, request, pk=None):
        """Get replies to a message"""
        message = self.get_object()
        if message.sender != request.user and message.recipient != request.user:
            return Response(
                {'error': 'شما اجازه دسترسی به این پیام را ندارید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        replies = message.replies.select_related('sender', 'recipient').order_by('created_at')
        serializer = MessageListSerializer(replies, many=True, context={'request': request})
        return Response(serializer.data)

