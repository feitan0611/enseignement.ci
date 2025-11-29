"""Vues pour la gestion des profils et disponibilités des enseignants.

Ce module fournit les endpoints pour :
- Gérer les matières enseignées
- Gérer les disponibilités
- Rechercher des enseignants
"""
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import TeacherSubject, Availability
from .serializers import (
    TeacherSubjectSerializer, AvailabilitySerializer, AvailabilityCreateSerializer
)
from accounts.models import TeacherProfile
from accounts.serializers import TeacherProfileSerializer

class TeacherSubjectViewSet(viewsets.ModelViewSet):
    """ViewSet pour gérer les matières enseignées par les professeurs.
    
    Les enseignants gèrent leurs propres matières.
    Les admins gèrent toutes les matières.
    Les autres utilisateurs ne voient que les matières des enseignants vérifiés.
    """
    serializer_class = TeacherSubjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    basename = 'teacher-subject'
    
    def get_queryset(self):
        """Filtre les matières selon le rôle de l'utilisateur."""
        if self.request.user.role == 'teacher':
            # Un enseignant ne voit que ses propres matières
            return TeacherSubject.objects.filter(teacher__user=self.request.user)
        elif self.request.user.role == 'admin':
            # Un admin voit toutes les matières
            return TeacherSubject.objects.all()
        # Les autres ne voient que les matières des enseignants vérifiés
        return TeacherSubject.objects.filter(teacher__is_verified=True)
    
    def perform_create(self, serializer):
        if self.request.user.role == 'teacher':
            teacher_profile = TeacherProfile.objects.get(user=self.request.user)
            serializer.save(teacher=teacher_profile)

class AvailabilityViewSet(viewsets.ModelViewSet):
    serializer_class = AvailabilitySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'teacher':
            return Availability.objects.filter(teacher__user=self.request.user)
        elif self.request.user.role == 'admin':
            return Availability.objects.all()
        return Availability.objects.filter(teacher__is_verified=True)
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return AvailabilityCreateSerializer
        return AvailabilitySerializer
    
    def perform_create(self, serializer):
        if self.request.user.role == 'teacher':
            teacher_profile = TeacherProfile.objects.get(user=self.request.user)
            serializer.save(teacher=teacher_profile)

class MyTeacherSubjectsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        if request.user.role != 'teacher':
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        subjects = TeacherSubject.objects.filter(teacher__user=request.user)
        serializer = TeacherSubjectSerializer(subjects, many=True)
        return Response(serializer.data)

class MyAvailabilitiesView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        if request.user.role != 'teacher':
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        availabilities = Availability.objects.filter(teacher__user=request.user)
        serializer = AvailabilitySerializer(availabilities, many=True)
        return Response(serializer.data)

class TeacherSearchView(APIView):
    """Vue pour rechercher des enseignants avec filtres.
    
    Permet aux parents de trouver des enseignants selon :
    - La matière enseignée
    - Le niveau d'études
    - La ville
    - Le prix horaire maximum
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        """Recherche et filtre les enseignants vérifiés.
        
        Query Parameters:
            subject: ID de la matière
            grade_level: ID du niveau d'études
            city: Ville (recherche insensible à la casse)
            max_price: Prix horaire maximum
        
        Returns:
            Liste des enseignants correspondant aux critères.
        """
        # Récupérer les paramètres de recherche
        subject_id = request.query_params.get('subject')
        grade_level_id = request.query_params.get('grade_level')
        city = request.query_params.get('city')
        max_price = request.query_params.get('max_price')
        
        # Commencer avec les enseignants vérifiés uniquement
        queryset = TeacherProfile.objects.filter(is_verified=True)
        
        # Appliquer les filtres optionnels
        if subject_id:
            # Filtrer par matière enseignée
            queryset = queryset.filter(subjects__subject_id=subject_id)
        
        if grade_level_id:
            # Filtrer par niveau d'études
            queryset = queryset.filter(subjects__grade_levels__id=grade_level_id)
        
        if city:
            # Recherche de la ville (insensible à la casse)
            queryset = queryset.filter(city__icontains=city)
        
        if max_price:
            # Filtrer par tarif horaire maximum
            queryset = queryset.filter(hourly_rate__lte=max_price)
        
        # Utiliser distinct() pour éviter les doublons dues aux jointures
        queryset = queryset.distinct()
        
        serializer = TeacherProfileSerializer(queryset, many=True)
        return Response(serializer.data)