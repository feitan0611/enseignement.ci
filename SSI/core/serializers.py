# core/serializers.py
from rest_framework import serializers
from .models import Subject, GradeLevel, Child

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'

class GradeLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = GradeLevel
        fields = '__all__'

class ChildSerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source='parent.user.get_full_name', read_only=True)
    
    class Meta:
        model = Child
        fields = '__all__'

class ChildCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Child
        fields = ('first_name', 'last_name', 'grade', 'special_needs')