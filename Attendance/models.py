from django.conf import settings
from django.db import models
from django.utils import timezone


class Attendance(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="کارمند",
        related_name='attendance_records',
    )
    date = models.DateField(default=timezone.now, verbose_name="تاریخ")
    time_in = models.TimeField(verbose_name="زمان ورود")
    time_out = models.TimeField(null=True, blank=True, verbose_name="زمان خروج")

    class Meta:
        verbose_name = "حضور و غیاب"
        verbose_name_plural = "لیست حضور و غیاب"