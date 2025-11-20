from django.urls import path

from Personnel import views

app_name = 'personnel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('manage/create/', views.create_personnel, name='create_personnel'),
    path('manage/pending/', views.pending_personnel, name='pending_personnel'),
    path('manage/<int:user_id>/approve/', views.approve_personnel, name='approve_personnel'),
    path('account/force-password-change/', views.force_password_change, name='force_password_change'),
]