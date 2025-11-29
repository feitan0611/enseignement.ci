# bookings/serializers.py
from rest_framework import serializers
from .models import Booking, Session
from accounts.serializers import UserSerializer
from core.serializers import SubjectSerializer, ChildSerializer

class BookingSerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source='parent.user.get_full_name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.user.get_full_name', read_only=True)
    child_name = serializers.CharField(source='child.first_name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    
    class Meta:
        model = Booking
        fields = '__all__'

class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ('teacher', 'child', 'subject', 'scheduled_date', 'duration_hours')

class BookingUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ('status',)

class SessionSerializer(serializers.ModelSerializer):
    booking_details = BookingSerializer(source='booking', read_only=True)
    
    class Meta:
        model = Session
        fields = '__all__'

class SessionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = ('actual_date', 'actual_duration', 'notes', 'is_completed')