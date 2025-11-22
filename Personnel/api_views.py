from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from django.contrib.auth import login, logout
from django.db.models import Q
from .models import Personnel
from .serializers import (
    PersonnelSerializer, PersonnelListSerializer, LoginSerializer,
    RegisterSerializer, PasswordChangeSerializer, StaffCreatePersonnelSerializer
)
from .decorators import approval_required


class PersonnelViewSet(viewsets.ModelViewSet):
    queryset = Personnel.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PersonnelListSerializer
        elif self.action == 'create':
            return StaffCreatePersonnelSerializer
        return PersonnelSerializer
    
    def get_queryset(self):
        if self.request.user.is_staff:
            return Personnel.objects.all()
        return Personnel.objects.filter(pk=self.request.user.pk)
    
    def get_permissions(self):
        if self.action == 'create':
            return [IsAdminUser()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile"""
        serializer = PersonnelSerializer(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        """Login endpoint"""
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)
            user_data = PersonnelSerializer(user).data
            return Response({
                'user': user_data,
                'message': 'ورود موفقیت‌آمیز بود.'
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """Logout endpoint"""
        logout(request)
        return Response({'message': 'خروج موفقیت‌آمیز بود.'})
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        """Self-registration endpoint"""
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'حساب کاربری شما ایجاد شد. لطفاً تا تایید سرپرست صبر کنید.',
                'user_id': user.id
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def change_password(self, request):
        """Change password endpoint"""
        serializer = PasswordChangeSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            user = request.user
            user.set_password(serializer.validated_data['new_password'])
            user.must_change_password = False
            user.save()
            return Response({'message': 'رمز عبور با موفقیت تغییر کرد.'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def approve(self, request, pk=None):
        """Approve a personnel account (staff only)"""
        user = self.get_object()
        if user.is_approved:
            return Response({'message': 'این کاربر از قبل تایید شده است.'})
        user.is_approved = True
        user.save()
        return Response({'message': f'کاربر {user.get_full_name() or user.username} با موفقیت تایید شد.'})
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def pending(self, request):
        """Get list of pending personnel (staff only)"""
        pending_users = Personnel.objects.filter(is_approved=False)
        serializer = PersonnelListSerializer(pending_users, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def search(self, request):
        """Search personnel by name or username"""
        query = request.query_params.get('q', '')
        if not query:
            return Response({'results': []})
        
        personnel = Personnel.objects.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(username__icontains=query) |
            Q(personnel_code__icontains=query)
        ).filter(is_approved=True)[:20]
        
        serializer = PersonnelListSerializer(personnel, many=True)
        return Response({'results': serializer.data})

