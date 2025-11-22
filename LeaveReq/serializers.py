from rest_framework import serializers
from .models import LeaveRequest
from Personnel.serializers import PersonnelListSerializer


class LeaveRequestSerializer(serializers.ModelSerializer):
    user = PersonnelListSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    leave_type_display = serializers.CharField(source='get_leave_type_display', read_only=True)
    
    class Meta:
        model = LeaveRequest
        fields = [
            'id', 'user', 'leave_type', 'leave_type_display',
            'start_datetime', 'end_datetime', 'reason',
            'status', 'status_display', 'created_at'
        ]
        read_only_fields = ['id', 'user', 'created_at']


class LeaveRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveRequest
        fields = ['leave_type', 'start_datetime', 'end_datetime', 'reason']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

