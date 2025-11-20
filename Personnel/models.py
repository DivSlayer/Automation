from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class Personnel(AbstractUser):
    personnel_code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name=_("شماره پرسنلی"),
        help_text=_("کد یکتا برای هر کارمند"),
    )
    department = models.CharField(
        max_length=100,
        verbose_name=_("دپارتمان/بخش"),
        blank=True,
    )
    position = models.CharField(
        max_length=100,
        verbose_name=_("سمت شغلی"),
        blank=True,
    )
    mobile = models.CharField(
        max_length=15,
        verbose_name=_("شماره موبایل"),
        blank=True,
    )
    address = models.TextField(
        blank=True,
        verbose_name=_("آدرس سکونت"),
    )
    is_approved = models.BooleanField(
        default=False,
        verbose_name=_("تایید شده توسط سرپرست"),
        help_text=_(
            "تا قبل از تایید، دسترسی کاربر به عملکردهای سیستم محدود خواهد بود."
        ),
    )
    must_change_password = models.BooleanField(
        default=False,
        verbose_name=_("الزام تغییر رمز عبور"),
        help_text=_("کاربر باید بعد از ورود رمز عبور خود را تغییر دهد."),
    )

    class Meta:
        verbose_name = _("کاربر سیستم")
        verbose_name_plural = _("کاربران سیستم")

    def __str__(self):
        full_name = self.get_full_name()
        identifier = self.personnel_code or self.username
        return f"{full_name or self.username} ({identifier})"