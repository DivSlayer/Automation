from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import LeaveRequest
from .serializers import LeaveRequestSerializer, LeaveRequestCreateSerializer
from Personnel.decorators import approval_required


class LeaveRequestViewSet(viewsets.ModelViewSet):
    serializer_class = LeaveRequestSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return LeaveRequest.objects.all().select_related('user')
        return LeaveRequest.objects.filter(user=user).select_related('user')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return LeaveRequestCreateSerializer
        return LeaveRequestSerializer
    
    def perform_create(self, serializer):
        # Check if user is approved
        if not self.request.user.is_approved:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('لطفاً تا تایید سرپرست صبر کنید.')
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        """Get pending leave requests (staff only)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'شما اجازه دسترسی به این بخش را ندارید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        pending = LeaveRequest.objects.filter(status='pending').select_related('user')
        serializer = self.get_serializer(pending, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Approve a leave request (staff only)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'شما اجازه تایید درخواست را ندارید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        leave_request = self.get_object()
        leave_request.status = 'approved'
        leave_request.save()
        serializer = self.get_serializer(leave_request)
        return Response({
            'message': 'درخواست مرخصی تایید شد.',
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Reject a leave request (staff only)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'شما اجازه رد درخواست را ندارید.'},
                status=status.HTTP_403_FORBIDDEN
            )
        leave_request = self.get_object()
        leave_request.status = 'rejected'
        leave_request.save()
        serializer = self.get_serializer(leave_request)
        return Response({
            'message': 'درخواست مرخصی رد شد.',
            'data': serializer.data
        })

