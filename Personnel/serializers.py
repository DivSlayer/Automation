from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Personnel


class PersonnelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personnel
        fields = [
            'id', 'username', 'personnel_code', 'first_name', 'last_name',
            'email', 'mobile', 'department', 'position', 'address',
            'is_staff', 'is_superuser', 'is_active', 'is_approved',
            'must_change_password', 'date_joined'
        ]
        read_only_fields = ['id', 'date_joined']


class PersonnelListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing personnel"""
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Personnel
        fields = ['id', 'username', 'full_name', 'personnel_code', 
                  'department', 'position', 'is_approved']
    
    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError('نام کاربری یا رمز عبور اشتباه است.')
            if not user.is_active:
                raise serializers.ValidationError('حساب کاربری غیرفعال است.')
            attrs['user'] = user
        else:
            raise serializers.ValidationError('نام کاربری و رمز عبور الزامی است.')
        return attrs


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = Personnel
        fields = [
            'username', 'personnel_code', 'first_name', 'last_name',
            'email', 'mobile', 'department', 'position', 'address',
            'password', 'password2'
        ]
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password2': 'رمزهای عبور مطابقت ندارند.'})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user = Personnel.objects.create_user(
            password=password,
            is_active=True,
            is_approved=False,
            **validated_data
        )
        return user


class StaffCreatePersonnelSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = Personnel
        fields = [
            'username', 'personnel_code', 'first_name', 'last_name',
            'email', 'mobile', 'department', 'position', 'address',
            'password', 'password2'
        ]
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password2': 'رمزهای عبور مطابقت ندارند.'})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user = Personnel.objects.create_user(
            password=password,
            is_active=True,
            is_approved=True,
            must_change_password=True,
            **validated_data
        )
        return user


class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)
    new_password2 = serializers.CharField(write_only=True, min_length=8)
    
    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password2']:
            raise serializers.ValidationError({'new_password2': 'رمزهای عبور جدید مطابقت ندارند.'})
        return attrs
    
    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError('رمز عبور فعلی اشتباه است.')
        return value

