# accounts/permissions.py
from rest_framework import permissions

class IsParent(permissions.BasePermission):
    """Permission pour les parents"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'parent'

class IsTeacher(permissions.BasePermission):
    """Permission pour les enseignants"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'teacher'

class IsAdmin(permissions.BasePermission):
    """Permission pour les administrateurs"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'

class IsParentOrAdmin(permissions.BasePermission):
    """Permission pour les parents ou administrateurs"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in ['parent', 'admin']

class IsTeacherOrAdmin(permissions.BasePermission):
    """Permission pour les enseignants ou administrateurs"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in ['teacher', 'admin']

class IsVerifiedTeacher(permissions.BasePermission):
    """Permission pour les enseignants vérifiés"""
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated and request.user.role == 'teacher'):
            return False
        try:
            return request.user.teacherprofile.is_verified
        except:
            return False

class IsOwnerOrAdmin(permissions.BasePermission):
    """Permission pour que le propriétaire ou admin accède à l'objet"""
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        # Vérifier si l'utilisateur est le propriétaire
        if hasattr(obj, 'user'):
            return obj.user == request.user
        if hasattr(obj, 'parent') and hasattr(obj.parent, 'user'):
            return obj.parent.user == request.user
        if hasattr(obj, 'teacher') and hasattr(obj.teacher, 'user'):
            return obj.teacher.user == request.user
        return False
