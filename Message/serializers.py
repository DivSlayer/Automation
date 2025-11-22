from rest_framework import serializers
from .models import Message, MessageAttachment
from Personnel.serializers import PersonnelListSerializer


class MessageAttachmentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()
    
    class Meta:
        model = MessageAttachment
        fields = ['id', 'file', 'file_url', 'original_name', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']
    
    def get_file_url(self, obj):
        if obj.file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.file.url)
        return None


class MessageSerializer(serializers.ModelSerializer):
    sender = PersonnelListSerializer(read_only=True)
    recipient = PersonnelListSerializer(read_only=True)
    recipient_id = serializers.IntegerField(write_only=True, required=False)
    attachments = MessageAttachmentSerializer(many=True, read_only=True)
    has_attachments = serializers.BooleanField(read_only=True)
    reply_to_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    reply_to_subject = serializers.CharField(source='reply_to.subject', read_only=True)
    
    class Meta:
        model = Message
        fields = [
            'id', 'sender', 'recipient', 'recipient_id', 'subject', 'body',
            'is_read', 'created_at', 'attachments', 'has_attachments',
            'reply_to', 'reply_to_id', 'reply_to_subject'
        ]
        read_only_fields = ['id', 'sender', 'is_read', 'created_at', 'reply_to']
    
    def create(self, validated_data):
        recipient_id = validated_data.pop('recipient_id', None)
        reply_to_id = validated_data.pop('reply_to_id', None)
        
        if recipient_id:
            from Personnel.models import Personnel
            validated_data['recipient'] = Personnel.objects.get(pk=recipient_id)
        
        validated_data['sender'] = self.context['request'].user
        
        if reply_to_id:
            validated_data['reply_to'] = Message.objects.get(pk=reply_to_id)
        
        return super().create(validated_data)


class MessageListSerializer(serializers.ModelSerializer):
    sender = PersonnelListSerializer(read_only=True)
    recipient = PersonnelListSerializer(read_only=True)
    has_attachments = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Message
        fields = [
            'id', 'sender', 'recipient', 'subject', 'body',
            'is_read', 'created_at', 'has_attachments', 'reply_to'
        ]

