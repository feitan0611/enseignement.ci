from django.contrib import admin
from .models import Booking, Session

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'parent', 'teacher', 'child', 'subject', 'status', 'scheduled_date', 'created_at')
    list_filter = ('status', 'scheduled_date', 'created_at')
    search_fields = ('parent__user__username', 'teacher__user__username', 'child__first_name', 'subject__name')
    readonly_fields = ('created_at',)
    actions = ['confirm_booking', 'cancel_booking']
    
    def confirm_booking(self, request, queryset):
        queryset.update(status='confirmed')
    confirm_booking.short_description = "Confirmer les réservations sélectionnées"
    
    def cancel_booking(self, request, queryset):
        queryset.update(status='cancelled')
    cancel_booking.short_description = "Annuler les réservations sélectionnées"

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking', 'actual_date', 'actual_duration', 'is_completed', 'created_at')
    list_filter = ('is_completed', 'actual_date', 'created_at')
    search_fields = ('booking__child__first_name', 'booking__teacher__user__username')
    readonly_fields = ('created_at',)
