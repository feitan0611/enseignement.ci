# payments/serializers.py
from rest_framework import serializers
from .models import Payment, PaymentHistory, Review, Report, UserBlock, Notification

class PaymentSerializer(serializers.ModelSerializer):
    booking_details = serializers.CharField(source='booking.__str__', read_only=True)
    
    class Meta:
        model = Payment
        fields = '__all__'

class PaymentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ('payment_method',)

class PaymentHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentHistory
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source='parent.user.get_full_name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.user.get_full_name', read_only=True)
    
    class Meta:
        model = Review
        fields = '__all__'

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ('rating', 'comment')

class ReportSerializer(serializers.ModelSerializer):
    reported_user_name = serializers.CharField(source='reported_user.get_full_name', read_only=True)
    reporter_name = serializers.CharField(source='reporter.get_full_name', read_only=True)
    
    class Meta:
        model = Report
        fields = '__all__'

class ReportCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ('reported_user', 'report_type', 'description', 'evidence')

class UserBlockSerializer(serializers.ModelSerializer):
    blocked_user_name = serializers.CharField(source='blocked_user.get_full_name', read_only=True)
    
    class Meta:
        model = UserBlock
        fields = '__all__'

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'

class MarkNotificationsReadSerializer(serializers.Serializer):
    notification_ids = serializers.ListField(
        child=serializers.IntegerField()
    )