from rest_framework import serializers
from .models import Attendance
from Personnel.serializers import PersonnelListSerializer


class AttendanceSerializer(serializers.ModelSerializer):
    user = PersonnelListSerializer(read_only=True)
    
    class Meta:
        model = Attendance
        fields = ['id', 'user', 'date', 'time_in', 'time_out']
        read_only_fields = ['id', 'user']


class AttendanceCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['date', 'time_in', 'time_out']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

