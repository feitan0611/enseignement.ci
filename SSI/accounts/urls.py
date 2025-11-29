# accounts/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'parents', views.ParentProfileViewSet, basename='parent-profile')
router.register(r'teachers', views.TeacherProfileViewSet, basename='teacher-profile')
router.register(r'diplomas', views.TeacherDiplomaViewSet, basename='teacher-diploma')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', views.UserRegistrationView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('profile/', views.UserProfileView.as_view(), name='profile'),
    path('change-password/', views.ChangePasswordView.as_view(), name='change-password'),
]