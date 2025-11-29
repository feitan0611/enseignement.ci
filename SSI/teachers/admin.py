from django.contrib import admin
from .models import TeacherSubject, Availability

@admin.register(TeacherSubject)
class TeacherSubjectAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'subject', 'created_at')
    list_filter = ('subject', 'created_at')
    search_fields = ('teacher__user__username', 'subject__name')
    readonly_fields = ('created_at',)

@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'day_of_week', 'start_time', 'end_time', 'created_at')
    list_filter = ('day_of_week', 'created_at')
    search_fields = ('teacher__user__username',)
    readonly_fields = ('created_at',)
