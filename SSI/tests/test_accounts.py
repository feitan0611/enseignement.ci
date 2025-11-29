# tests/test_accounts.py
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from accounts.models import User, ParentProfile, TeacherProfile

class UserRegistrationTestCase(APITestCase):
    """Tests pour l'enregistrement des utilisateurs"""
    
    def test_register_parent(self):
        """Tester l'enregistrement d'un parent"""
        data = {
            'username': 'parent1',
            'email': 'parent@example.com',
            'password': 'password123',
            'first_name': 'Jean',
            'last_name': 'Dupont',
            'role': 'parent',
            'phone_number': '+33612345678'
        }
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='parent1').exists())
    
    def test_register_teacher(self):
        """Tester l'enregistrement d'un enseignant"""
        data = {
            'username': 'teacher1',
            'email': 'teacher@example.com',
            'password': 'password123',
            'first_name': 'Marie',
            'last_name': 'Martin',
            'role': 'teacher',
            'phone_number': '+33687654321'
        }
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username='teacher1').exists())

class UserLoginTestCase(APITestCase):
    """Tests pour la connexion des utilisateurs"""
    
    def setUp(self):
        """Créer un utilisateur de test"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            role='parent'
        )
    
    def test_login_success(self):
        """Tester une connexion réussie"""
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('user', response.data)
    
    def test_login_failure(self):
        """Tester une connexion échouée"""
        data = {
            'username': 'testuser',
            'password': 'wrongpassword'
        }
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
