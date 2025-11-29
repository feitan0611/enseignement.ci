# utils/helpers.py
from rest_framework.response import Response
from rest_framework import status

def create_success_response(message, data=None, status_code=status.HTTP_200_OK):
    """Crée une réponse de succès standardisée"""
    response = {'success': True, 'message': message}
    if data:
        response['data'] = data
    return Response(response, status=status_code)

def create_error_response(message, error_code=None, status_code=status.HTTP_400_BAD_REQUEST):
    """Crée une réponse d'erreur standardisée"""
    response = {'success': False, 'message': message}
    if error_code:
        response['error_code'] = error_code
    return Response(response, status=status_code)

def get_user_profile(user):
    """Récupère le profil associé à un utilisateur"""
    from accounts.models import ParentProfile, TeacherProfile
    
    if user.role == 'parent':
        try:
            return ParentProfile.objects.get(user=user)
        except ParentProfile.DoesNotExist:
            return None
    elif user.role == 'teacher':
        try:
            return TeacherProfile.objects.get(user=user)
        except TeacherProfile.DoesNotExist:
            return None
    return None

def check_user_permission(user, resource_owner, allow_admin=True):
    """Vérifie les permissions d'accès à une ressource"""
    if allow_admin and user.role == 'admin':
        return True
    return user == resource_owner

def calculate_average_rating(teacher_profile):
    """Calcule la note moyenne d'un enseignant"""
    from payments.models import Review
    
    reviews = Review.objects.filter(teacher=teacher_profile, is_approved=True)
    if not reviews.exists():
        return 0
    
    total = sum(review.rating for review in reviews)
    return round(total / reviews.count(), 2)

def generate_transaction_id(prefix='TX', booking_id=None):
    """Génère un ID de transaction unique"""
    from django.utils import timezone
    timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
    if booking_id:
        return f"{prefix}{timestamp}{booking_id}"
    return f"{prefix}{timestamp}"

def send_notification(user, notification_type, title, message, related_object_id=None):
    """Crée une notification pour un utilisateur"""
    from payments.models import Notification
    
    notification = Notification.objects.create(
        user=user,
        notification_type=notification_type,
        title=title,
        message=message,
        related_object_id=related_object_id
    )
    return notification
