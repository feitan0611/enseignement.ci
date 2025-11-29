from django.contrib import admin
from .models import Subject, GradeLevel, Child

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)

@admin.register(GradeLevel)
class GradeLevelAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'parent', 'grade', 'created_at')
    list_filter = ('grade', 'created_at')
    search_fields = ('first_name', 'last_name', 'parent__user__username')
    readonly_fields = ('created_at',)
