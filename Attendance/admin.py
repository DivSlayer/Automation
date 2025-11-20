from django.contrib import admin

from Attendance.models import Attendance

admin.site.site_header = "Attendance Management System"

admin.site.register(Attendance)