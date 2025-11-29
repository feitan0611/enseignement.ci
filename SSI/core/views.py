"""Vues pour la gestion des données centrales du système.

Ce module fournit les endpoints pour :
- Les matières (sujets) d'enseignement
- Les niveaux d'études (grades)
- Les enfants des parents
"""
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from .models import Subject, GradeLevel, Child
from .serializers import SubjectSerializer, GradeLevelSerializer, ChildSerializer, ChildCreateSerializer

class SubjectViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour consulter les matières d'enseignement disponibles.
    
    ReadOnly : Les utilisateurs ne peuvent que consulter les matières.
    Les matières sont gérées par les administrateurs via l'interface admin.
    """
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    basename = 'subject'

class GradeLevelViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour consulter les niveaux d'études disponibles.
    
    ReadOnly : Les utilisateurs ne peuvent que consulter les niveaux.
    Les niveaux sont gérés par les administrateurs via l'interface admin.
    """
    queryset = GradeLevel.objects.all()
    serializer_class = GradeLevelSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    basename = 'grade-level'

class ChildViewSet(viewsets.ModelViewSet):
    """ViewSet pour gérer les enfants des parents.
    
    Les parents peuvent créer, voir, modifier et supprimer les enfants
    qui leur appartiennent. Les admins peuvent gérer tous les enfants.
    """
    serializer_class = ChildSerializer
    permission_classes = [permissions.IsAuthenticated]
    basename = 'child'
    
    def get_queryset(self):
        """Filtre les enfants selon le rôle de l'utilisateur.
        
        Returns:
            QuerySet des enfants accessibles à l'utilisateur.
        """
        if self.request.user.role == 'parent':
            # Un parent ne voit que ses enfants
            return Child.objects.filter(parent__user=self.request.user)
        elif self.request.user.role == 'admin':
            # Un admin voit tous les enfants
            return Child.objects.all()
        # Les autres n'ont accès à aucun enfant
        return Child.objects.none()
    
    def get_serializer_class(self):
        """Utilise un serializer différent pour la création.
        
        Lors de la création/modification, utilise ChildCreateSerializer
        pour des validations spécifiques. Pour la lecture, utilise
        ChildSerializer avec relations imbriquées.
        """
        if self.action in ['create', 'update']:
            return ChildCreateSerializer
        return ChildSerializer
    
    def perform_create(self, serializer):
        """Associe l'enfant au parent connecté lors de la création."""
        if self.request.user.role == 'parent':
            parent_profile = self.request.user.parentprofile
            serializer.save(parent=parent_profile)