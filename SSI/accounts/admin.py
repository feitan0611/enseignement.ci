from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ParentProfile, TeacherProfile, TeacherDiploma

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_verified', 'is_staff')
    list_filter = ('role', 'is_verified', 'is_staff', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    fieldsets = UserAdmin.fieldsets + (
        ('Profil Personnel', {'fields': ('role', 'phone_number', 'profile_picture', 'is_verified', 'created_at')}),
    )

@admin.register(ParentProfile)
class ParentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'city', 'created_at')
    list_filter = ('city', 'created_at')
    search_fields = ('user__username', 'user__email', 'city')
    readonly_fields = ('created_at',)

@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'experience_years', 'hourly_rate', 'is_verified', 'city', 'created_at')
    list_filter = ('is_verified', 'city', 'created_at')
    search_fields = ('user__username', 'user__email', 'city', 'bio')
    readonly_fields = ('created_at',)
    actions = ['verify_teachers', 'unverify_teachers']
    
    def verify_teachers(self, request, queryset):
        queryset.update(is_verified=True)
    verify_teachers.short_description = "Vérifier les enseignants sélectionnés"
    
    def unverify_teachers(self, request, queryset):
        queryset.update(is_verified=False)
    unverify_teachers.short_description = "Retirer la vérification des enseignants sélectionnés"

@admin.register(TeacherDiploma)
class TeacherDiplomaAdmin(admin.ModelAdmin):
    list_display = ('diploma_name', 'teacher', 'year_obtained', 'created_at')
    list_filter = ('year_obtained', 'created_at')
    search_fields = ('diploma_name', 'teacher__user__username', 'institution')
    readonly_fields = ('created_at',)
