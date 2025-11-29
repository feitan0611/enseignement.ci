from django.contrib import admin
from .models import Conversation, Message, PriceNegotiation

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id', 'parent', 'teacher', 'subject', 'is_active', 'created_at', 'updated_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('parent__user__username', 'teacher__user__username', 'subject')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'conversation', 'sender', 'is_read', 'timestamp')
    list_filter = ('is_read', 'timestamp')
    search_fields = ('conversation__id', 'sender__username', 'content')
    readonly_fields = ('timestamp',)

@admin.register(PriceNegotiation)
class PriceNegotiationAdmin(admin.ModelAdmin):
    list_display = ('id', 'conversation', 'proposed_by', 'proposed_price', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('conversation__id', 'proposed_by__username')
    readonly_fields = ('created_at',)
