# messaging/serializers.py
from rest_framework import serializers
from .models import Conversation, Message, PriceNegotiation


class ConversationSerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source='parent.user.get_full_name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.user.get_full_name', read_only=True)
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Conversation
        fields = '__all__'
    
    def get_last_message(self, obj):
        last_message = obj.messages.last()
        if last_message:
            return last_message.content
        return None
    
    def get_unread_count(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.messages.filter(is_read=False).exclude(sender=request.user).count()
        return 0

class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.get_full_name', read_only=True)
    sender_role = serializers.CharField(source='sender.role', read_only=True)
    
    class Meta:
        model = Message
        fields = '__all__'

class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ('content',)

class PriceNegotiationSerializer(serializers.ModelSerializer):
    proposed_by_name = serializers.CharField(source='proposed_by.get_full_name', read_only=True)
    
    class Meta:
        model = PriceNegotiation
        fields = '__all__'

class PriceNegotiationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceNegotiation
        fields = ('proposed_price',)