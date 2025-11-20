from django.urls import path
from . import views

app_name = 'message'

urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('outbox/', views.outbox, name='outbox'),
    path('details/<int:message_id>', views.message_detail, name='details'),
    path('send/', views.send_message, name='send'),
]