# utils/exceptions.py
from rest_framework.exceptions import APIException
from rest_framework import status

class CustomAPIException(APIException):
    """Exception API personnalisée"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Une erreur est survenue.'
    default_code = 'error'

class InvalidRoleException(CustomAPIException):
    """Exception pour un rôle invalide"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Rôle d\'utilisateur invalide.'
    default_code = 'invalid_role'

class UserNotVerifiedException(CustomAPIException):
    """Exception pour un utilisateur non vérifié"""
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'Utilisateur non vérifié.'
    default_code = 'user_not_verified'

class InsufficientPermissionsException(CustomAPIException):
    """Exception pour permissions insuffisantes"""
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'Permissions insuffisantes.'
    default_code = 'insufficient_permissions'

class ResourceNotFoundException(CustomAPIException):
    """Exception pour ressource non trouvée"""
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'Ressource non trouvée.'
    default_code = 'not_found'

class InvalidStatusTransitionException(CustomAPIException):
    """Exception pour transition d'état invalide"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Transition d\'état invalide.'
    default_code = 'invalid_status_transition'
