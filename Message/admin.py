from django.contrib import admin

from Message.models import Message, MessageAttachment


class MessageAttachmentInline(admin.TabularInline):
    model = MessageAttachment
    extra = 0
    readonly_fields = ('original_name', 'file', 'uploaded_at')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'sender', 'recipient', 'reply_to', 'created_at', 'is_read')
    search_fields = ('subject', 'body', 'sender__username', 'recipient__username')
    list_filter = ('is_read', 'created_at')
    inlines = [MessageAttachmentInline]