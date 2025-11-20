from django.urls import path
from . import views

app_name = 'leave_request'

urlpatterns = [
    path('', views.leave_list, name='list'),
    path('new/', views.create_leave, name='create'),
    path('manage/', views.manage_leaves, name='manage_list'),
    
    # Action URLs (links for the buttons)
    path('approve/<int:leave_id>/', views.approve_leave, name='approve'),
    path('reject/<int:leave_id>/', views.reject_leave, name='reject'),
]