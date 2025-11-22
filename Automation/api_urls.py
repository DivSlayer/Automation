from django.urls import path, include
from rest_framework.routers import DefaultRouter
from Personnel.api_views import PersonnelViewSet
from Message.api_views import MessageViewSet
from Attendance.api_views import AttendanceViewSet
from LeaveReq.api_views import LeaveRequestViewSet

router = DefaultRouter()
router.register(r'personnel', PersonnelViewSet, basename='personnel')
router.register(r'messages', MessageViewSet, basename='message')
router.register(r'attendance', AttendanceViewSet, basename='attendance')
router.register(r'leaves', LeaveRequestViewSet, basename='leave')

urlpatterns = [
    path('api/', include(router.urls)),
]

