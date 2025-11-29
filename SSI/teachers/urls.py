# teachers/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'subjects', views.TeacherSubjectViewSet, basename='teacher-subject')
router.register(r'availabilities', views.AvailabilityViewSet, basename='availability')

urlpatterns = [
    path('', include(router.urls)),
    path('my-subjects/', views.MyTeacherSubjectsView.as_view(), name='my-subjects'),
    path('my-availabilities/', views.MyAvailabilitiesView.as_view(), name='my-availabilities'),
    path('search/', views.TeacherSearchView.as_view(), name='teacher-search'),
]