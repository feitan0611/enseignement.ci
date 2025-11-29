"""Vue d'authentification et de gestion des utilisateurs.

Ce module fournit les endpoints pour :
- L'inscription des utilisateurs
- La connexion/déconnexion
- La gestion des profils utilisateur
- La modification du mot de passe
"""
from rest_framework import viewsets, permissions, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import login, logout, authenticate
from django.db import transaction
from .models import User, ParentProfile, TeacherProfile, TeacherDiploma
from .serializers import (
    UserSerializer, UserRegistrationSerializer, LoginSerializer,
    ParentProfileSerializer, ParentProfileCreateSerializer,
    TeacherProfileSerializer, TeacherProfileCreateSerializer,
    TeacherDiplomaSerializer
)

class UserRegistrationView(APIView):
    """Vue pour l'inscription de nouveaux utilisateurs.
    
    Accepte POST avec email, password, first_name, last_name et role.
    Crée automatiquement le profil spécifique au rôle (Parent/Enseignant).
    """
    permission_classes = [permissions.AllowAny]
    
    @transaction.atomic  # Assure que tout est créé ou rien n'est créé
    def post(self, request):
        """Crée un nouvel utilisateur et son profil associé.
        
        Args:
            request: Requête POST avec les données d'inscription.
        
        Returns:
            Utilisateur créé avec status 201, ou erreurs avec status 400.
        """
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            
            # Créer le profil selon le rôle de l'utilisateur
            if user.role == 'parent':
                ParentProfile.objects.create(user=user)
            elif user.role == 'teacher':
                TeacherProfile.objects.create(user=user)
            
            return Response({
                'message': 'Utilisateur créé avec succès',
                'user': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    """Vue pour la connexion des utilisateurs.
    
    Accepte POST avec email et password.
    Retourne les informations de l'utilisateur si authentification réussie.
    """
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        """Authentifie l'utilisateur et crée une session.
        
        Args:
            request: Requête POST avec email et password.
        
        Returns:
            Informations de l'utilisateur, ou erreurs avec status 400.
        """
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            login(request, user)  # Crée la session Django
            return Response({
                'message': 'Connexion réussie',
                'user': UserSerializer(user).data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    """Vue pour la déconnexion des utilisateurs.
    
    Supprime la session de l'utilisateur.
    """
    def post(self, request):
        """Déconnecte l'utilisateur en supprimant sa session.
        
        Returns:
            Message de succès de déconnexion.
        """
        logout(request)
        return Response({'message': 'Déconnexion réussie'})

class UserProfileView(APIView):
    """Vue pour consulter et modifier le profil utilisateur.
    
    GET: Retourne les informations de l'utilisateur connecté.
    PUT: Modifie les informations de l'utilisateur.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        """Retourne le profil de l'utilisateur connecté.
        
        Returns:
            Les données du profil utilisateur.
        """
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    
    def put(self, request):
        """Modifie le profil de l'utilisateur connecté.
        
        Args:
            request: Requête avec données à mettre à jour.
        
        Returns:
            Profil mis à jour ou erreurs de validation.
        """
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChangePasswordView(APIView):
    """Vue pour changer le mot de passe utilisateur.
    
    Nécessite l'ancien mot de passe pour sécurité.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def put(self, request):
        """Change le mot de passe de l'utilisateur connecté.
        
        Args:
            request: Doit contenir old_password et new_password.
        
        Returns:
            Message de succès ou erreur d'ancien mot de passe incorrect.
        """
        user = request.user
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')
        
        # Vérifier que l'ancien mot de passe est correct
        if not user.check_password(old_password):
            return Response(
                {'error': 'Ancien mot de passe incorrect'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Définir et sauvegarder le nouveau mot de passe
        user.set_password(new_password)
        user.save()
        return Response({'message': 'Mot de passe modifié avec succès'})

class ParentProfileViewSet(viewsets.ModelViewSet):
    serializer_class = ParentProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'parent':
            return ParentProfile.objects.filter(user=self.request.user)
        elif self.request.user.role == 'admin':
            return ParentProfile.objects.all()
        return ParentProfile.objects.none()
    
    def perform_create(self, serializer):
        if self.request.user.role == 'parent':
            serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        if request.user.role != 'parent':
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            profile = ParentProfile.objects.get(user=request.user)
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        except ParentProfile.DoesNotExist:
            return Response(
                {'error': 'Profil non trouvé'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class TeacherProfileViewSet(viewsets.ModelViewSet):
    serializer_class = TeacherProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'teacher':
            return TeacherProfile.objects.filter(user=self.request.user)
        elif self.request.user.role == 'admin':
            return TeacherProfile.objects.all()
        return TeacherProfile.objects.filter(is_verified=True)
    
    def perform_create(self, serializer):
        if self.request.user.role == 'teacher':
            serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        if request.user.role != 'teacher':
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            profile = TeacherProfile.objects.get(user=request.user)
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        except TeacherProfile.DoesNotExist:
            return Response(
                {'error': 'Profil non trouvé'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAdminUser])
    def verify(self, request, pk=None):
        teacher = self.get_object()
        teacher.is_verified = True
        teacher.save()
        return Response({'message': 'Enseignant vérifié avec succès'})

class TeacherDiplomaViewSet(viewsets.ModelViewSet):
    serializer_class = TeacherDiplomaSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'teacher':
            return TeacherDiploma.objects.filter(teacher__user=self.request.user)
        elif self.request.user.role == 'admin':
            return TeacherDiploma.objects.all()
        return TeacherDiploma.objects.none()
    
    def perform_create(self, serializer):
        if self.request.user.role == 'teacher':
            teacher_profile = TeacherProfile.objects.get(user=self.request.user)
            serializer.save(teacher=teacher_profile)