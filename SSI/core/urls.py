# core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'subjects', views.SubjectViewSet, basename='subject')
router.register(r'grade-levels', views.GradeLevelViewSet, basename='grade-level')
router.register(r'children', views.ChildViewSet, basename='child')

urlpatterns = [
    path('', include(router.urls)),
]