from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

from Personnel.models import Personnel


@admin.register(Personnel)
class PersonnelAdmin(UserAdmin):
    list_display = (
        'username',
        'get_full_name',
        'personnel_code',
        'department',
        'position',
        'is_approved',
        'is_active',
        'is_staff',
    )
    list_filter = ('is_staff', 'is_superuser', 'department', 'is_approved')
    search_fields = ('username', 'first_name', 'last_name', 'personnel_code', 'department')
    fieldsets = UserAdmin.fieldsets + (
        (
            _('اطلاعات سازمانی'),
            {
                'fields': (
                    'personnel_code',
                    'department',
                    'position',
                    'mobile',
                    'address',
                    'is_approved',
                    'must_change_password',
                )
            },
        ),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            _('اطلاعات سازمانی'),
            {
                'classes': ('wide',),
                'fields': (
                    'personnel_code',
                    'department',
                    'position',
                    'mobile',
                    'address',
                ),
            },
        ),
    )
    ordering = ('username',)
