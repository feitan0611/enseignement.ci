"""Modèles d'authentification et de gestion des utilisateurs.

Ce module contient les modèles pour la gestion des utilisateurs avec
trois rôles principaux : Parent, Enseignant et Administrateur.
"""
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Modèle utilisateur personnalisé basé sur AbstractUser.
    
    Étend le modèle Django par défaut avec des champs supplémentaires
    pour gérer les rôles, les photos de profil et la vérification.
    
    Attributes:
        role: Le rôle de l'utilisateur (parent, teacher, admin)
        phone_number: Numéro de téléphone de l'utilisateur
        profile_picture: Photo de profil (optionnel)
        is_verified: Indique si l'utilisateur est vérifié
        created_at: Date de création du compte
    """
    ROLE_CHOICES = [
        ('parent', 'Parent'),
        ('teacher', 'Enseignant'),
        ('admin', 'Administrateur'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, help_text="Rôle de l'utilisateur")
    phone_number = models.CharField(max_length=20, help_text="Numéro de téléphone de contact")
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True, help_text="Photo de profil")
    is_verified = models.BooleanField(default=False, help_text="Vérification du compte")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Date de création")

    def __str__(self):
        """Retourne la représentation string de l'utilisateur."""
        return f"{self.username} ({self.role})"

class ParentProfile(models.Model):
    """Profil étendu pour les parents.
    
    Contient les informations supplémentaires spécifiques aux parents
    telles que l'adresse et la ville.
    
    Attributes:
        user: Référence One-to-One vers l'utilisateur
        address: Adresse du parent
        city: Ville du parent
        created_at: Date de création du profil
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, help_text="Utilisateur associé")
    address = models.TextField(help_text="Adresse complète")
    city = models.CharField(max_length=100, help_text="Ville de résidence")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Retourne le nom du parent."""
        return f"Parent: {self.user.get_full_name()}"

class TeacherProfile(models.Model):
    """Profil étendu pour les enseignants.
    
    Contient les informations professionnelles des enseignants comme
    la biographie, l'expérience, le taux horaire et les qualifications.
    
    Attributes:
        user: Référence One-to-One vers l'utilisateur
        bio: Biographie professionnelle
        experience_years: Années d'expérience
        hourly_rate: Tarif horaire
        is_negotiable: Si le tarif est négociable
        address: Adresse de l'enseignant
        city: Ville de l'enseignant
        is_verified: Si le profil est vérifié par un administrateur
        created_at: Date de création du profil
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, help_text="Utilisateur associé")
    bio = models.TextField(help_text="Description professionnelle")
    experience_years = models.IntegerField(default=0, help_text="Années d'expérience")
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, help_text="Tarif horaire")
    is_negotiable = models.BooleanField(default=False, help_text="Tarif négociable")
    address = models.TextField(help_text="Adresse")
    city = models.CharField(max_length=100, help_text="Ville")
    is_verified = models.BooleanField(default=False, help_text="Vérifié par admin")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Retourne le nom de l'enseignant."""
        return f"Enseignant: {self.user.get_full_name()}"

class TeacherDiploma(models.Model):
    """Modèle pour les diplômes et qualifications des enseignants.
    
    Permet de stocker les diplômes, certifications et qualifications
    des enseignants avec des preuves documentaires.
    
    Attributes:
        teacher: Référence vers le profil enseignant
        diploma_name: Nom du diplôme ou certification
        institution: Institution qui a délivré le diplôme
        year_obtained: Année d'obtention
        file_proof: Fichier justificatif (pdf, image, etc.)
        created_at: Date d'ajout du diplôme
    """
    teacher = models.ForeignKey(
        TeacherProfile, 
        on_delete=models.CASCADE, 
        related_name='diplomas',
        help_text="Enseignant propriétaire du diplôme"
    )
    diploma_name = models.CharField(max_length=200, help_text="Nom du diplôme")
    institution = models.CharField(max_length=200, help_text="Institution")
    year_obtained = models.IntegerField(help_text="Année d'obtention")
    file_proof = models.FileField(upload_to='diplomas/', null=True, blank=True, help_text="Fichier justificatif")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Retourne le diplôme et l'enseignant."""
        return f"{self.diploma_name} - {self.teacher.user.get_full_name()}"
