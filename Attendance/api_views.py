from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.utils import timezone
from .models import Attendance
from .serializers import AttendanceSerializer, AttendanceCreateSerializer
from Personnel.decorators import approval_required


class AttendanceViewSet(viewsets.ModelViewSet):
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Attendance.objects.all().select_related('user')
        return Attendance.objects.filter(user=user).select_related('user')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return AttendanceCreateSerializer
        return AttendanceSerializer
    
    def perform_create(self, serializer):
        # Check if user is approved
        if not self.request.user.is_approved:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('لطفاً تا تایید سرپرست صبر کنید.')
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['post'])
    def clock_in(self, request):
        """Clock in for today"""
        if not request.user.is_approved:
            return Response(
                {'error': 'لطفاً تا تایید سرپرست صبر کنید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        today = timezone.localdate()
        attendance, created = Attendance.objects.get_or_create(
            user=request.user,
            date=today,
            defaults={'time_in': timezone.localtime().time()}
        )
        
        if not created:
            return Response(
                {'error': 'ورود امروز شما قبلاً ثبت شده است.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = self.get_serializer(attendance)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'])
    def clock_out(self, request):
        """Clock out for today"""
        if not request.user.is_approved:
            return Response(
                {'error': 'لطفاً تا تایید سرپرست صبر کنید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        today = timezone.localdate()
        attendance = Attendance.objects.filter(
            user=request.user,
            date=today
        ).first()
        
        if not attendance:
            return Response(
                {'error': 'ابتدا باید ورود خود را ثبت کنید.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if attendance.time_out:
            return Response(
                {'error': 'خروج امروز شما قبلاً ثبت شده است.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        attendance.time_out = timezone.localtime().time()
        attendance.save()
        
        serializer = self.get_serializer(attendance)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def today(self, request):
        """Get today's attendance"""
        today = timezone.localdate()
        attendance = Attendance.objects.filter(
            user=request.user,
            date=today
        ).first()
        
        if attendance:
            serializer = self.get_serializer(attendance)
            return Response(serializer.data)
        return Response({'message': 'امروز ورود ثبت نشده است.'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def all(self, request):
        """Get all attendance records (staff only)"""
        return super().list(request)

