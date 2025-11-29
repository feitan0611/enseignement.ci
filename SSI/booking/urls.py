# bookings/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'bookings', views.BookingViewSet, basename='booking')
router.register(r'sessions', views.SessionViewSet, basename='session')

urlpatterns = [
    path('', include(router.urls)),
    path('my-bookings/', views.MyBookingsView.as_view(), name='my-bookings'),
    path('teacher-bookings/', views.TeacherBookingsView.as_view(), name='teacher-bookings'),
    path('bookings/<int:pk>/confirm/', views.ConfirmBookingView.as_view(), name='confirm-booking'),
    path('bookings/<int:pk>/cancel/', views.CancelBookingView.as_view(), name='cancel-booking'),
]