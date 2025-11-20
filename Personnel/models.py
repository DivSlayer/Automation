from django.db import models
from django.contrib.auth.models import User

class Personnel(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='personnel', verbose_name="کاربری")
    personnel_code = models.CharField(max_length=20, unique=True, verbose_name="شماره پرسنلی")
    department = models.CharField(max_length=100, verbose_name="دپارتمان/بخش")
    position = models.CharField(max_length=100, verbose_name="سمت شغلی")
    mobile = models.CharField(max_length=11, verbose_name="شماره موبایل")
    address = models.TextField(blank=True, verbose_name="آدرس سکونت")

    class Meta:
        verbose_name = "پرونده پرسنلی"
        verbose_name_plural = "پرونده‌های پرسنلی"

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.personnel_code})"