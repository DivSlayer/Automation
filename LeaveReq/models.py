from django.db import models
from django.contrib.auth.models import User

class LeaveRequest(models.Model):
    LEAVE_TYPES = (('daily', 'روزانه'), ('hourly', 'ساعتی'))
    STATUS_CHOICES = (('pending', 'در انتظار'), ('approved', 'تایید'), ('rejected', 'رد'))

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="کارمند")
    leave_type = models.CharField(max_length=10, choices=LEAVE_TYPES, verbose_name="نوع")
    start_datetime = models.DateTimeField(verbose_name="شروع")
    end_datetime = models.DateTimeField(verbose_name="پایان")
    reason = models.TextField(verbose_name="دلیل")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "درخواست مرخصی"
        verbose_name_plural = "درخواست‌های مرخصی"