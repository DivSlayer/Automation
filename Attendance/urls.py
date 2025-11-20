from django.urls import path
from . import views

app_name = 'attendance'

urlpatterns = [
    path('in/', views.clock_in, name='clock_in'),
    path('out/', views.clock_out, name='clock_out'),
    path('list/', views.attendance_list, name='list'),
    path('manage-list/', views.manage_attendance, name='manage_list'),
]