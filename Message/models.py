from django.conf import settings
from django.db import models



def get_attachment_path(instance, filename):
    return f'message_attachments/{instance.message.id}/{filename}'

class Message(models.Model):
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='sent_messages',
        on_delete=models.CASCADE,
        verbose_name="فرستنده",
    )
    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='received_messages',
        on_delete=models.CASCADE,
        verbose_name="گیرنده",
    )
    subject = models.CharField(max_length=255, verbose_name="موضوع")
    body = models.TextField(verbose_name="متن پیام")
    is_read = models.BooleanField(default=False, verbose_name="خوانده شده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")
    reply_to = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        related_name='replies',
        on_delete=models.CASCADE,
        verbose_name="در پاسخ به",
    )

    class Meta:
        verbose_name = "پیام"
        verbose_name_plural = "پیام‌ها"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject} - {self.sender} ➜ {self.recipient}"

    @property
    def has_attachments(self):
        return self.attachments.exists()


class MessageAttachment(models.Model):
    message = models.ForeignKey(
        Message,
        related_name='attachments',
        on_delete=models.CASCADE,
        verbose_name="پیام",
    )
    file = models.FileField(
        upload_to=get_attachment_path,
        verbose_name="فایل پیوست",
    )
    original_name = models.CharField(max_length=255, blank=True, verbose_name="نام فایل")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "پیوست پیام"
        verbose_name_plural = "پیوست‌های پیام"
        ordering = ['-uploaded_at']

    def save(self, *args, **kwargs):
        if not self.original_name and self.file:
            self.original_name = self.file.name
        super().save(*args, **kwargs)

    def __str__(self):
        return self.original_name or self.file.name