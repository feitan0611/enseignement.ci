# teachers/serializers.py
from rest_framework import serializers
from .models import TeacherSubject, Availability
from core.models import Subject, GradeLevel
from core.serializers import SubjectSerializer, GradeLevelSerializer

class TeacherSubjectSerializer(serializers.ModelSerializer):
    subject = SubjectSerializer(read_only=True)
    grade_levels = GradeLevelSerializer(many=True, read_only=True)
    subject_id = serializers.PrimaryKeyRelatedField(
        queryset=Subject.objects.all(), source='subject', write_only=True
    )
    grade_level_ids = serializers.PrimaryKeyRelatedField(
        queryset=GradeLevel.objects.all(), many=True, source='grade_levels', write_only=True
    )
    
    class Meta:
        model = TeacherSubject
        fields = '__all__'

class AvailabilitySerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.user.get_full_name', read_only=True)
    
    class Meta:
        model = Availability
        fields = '__all__'

class AvailabilityCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Availability
        fields = ('day_of_week', 'start_time', 'end_time')