# bookings/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import Booking, Session
from .serializers import (
    BookingSerializer, BookingCreateSerializer, BookingUpdateSerializer,
    SessionSerializer, SessionCreateSerializer
)

class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Booking.objects.filter(parent__user=user)
        elif user.role == 'teacher':
            return Booking.objects.filter(teacher__user=user)
        elif user.role == 'admin':
            return Booking.objects.all()
        return Booking.objects.none()
    
    def get_serializer_class(self):
        if self.action in ['create']:
            return BookingCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return BookingUpdateSerializer
        return BookingSerializer
    
    def perform_create(self, serializer):
        if self.request.user.role == 'parent':
            parent_profile = self.request.user.parentprofile
            serializer.save(parent=parent_profile, status='pending')
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        booking = self.get_object()
        
        if request.user.role != 'teacher' or booking.teacher.user != request.user:
            return Response(
                {'error': 'Seul l\'enseignant peut confirmer la réservation'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        booking.status = 'confirmed'
        booking.save()
        
        serializer = self.get_serializer(booking)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        user = request.user
        
        # Vérifier que l'utilisateur peut annuler
        if user.role == 'parent' and booking.parent.user != user:
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        if user.role == 'teacher' and booking.teacher.user != user:
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        booking.status = 'cancelled'
        booking.save()
        
        serializer = self.get_serializer(booking)
        return Response(serializer.data)

class SessionViewSet(viewsets.ModelViewSet):
    serializer_class = SessionSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Session.objects.filter(booking__parent__user=user)
        elif user.role == 'teacher':
            return Session.objects.filter(booking__teacher__user=user)
        elif user.role == 'admin':
            return Session.objects.all()
        return Session.objects.none()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return SessionCreateSerializer
        return SessionSerializer
    
    def perform_create(self, serializer):
        booking = serializer.validated_data['booking']
        
        # Vérifier que l'utilisateur peut créer une session
        user = self.request.user
        if user.role == 'teacher' and booking.teacher.user != user:
            raise permissions.PermissionDenied("Accès non autorisé")
        
        serializer.save()

class MyBookingsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        user = request.user
        if user.role == 'parent':
            bookings = Booking.objects.filter(parent__user=user)
        elif user.role == 'teacher':
            bookings = Booking.objects.filter(teacher__user=user)
        else:
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

class TeacherBookingsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        if request.user.role != 'teacher':
            return Response(
                {'error': 'Accès non autorisé'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        bookings = Booking.objects.filter(teacher__user=request.user)
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

class ConfirmBookingView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, pk):
        try:
            booking = Booking.objects.get(id=pk)
            
            if request.user.role != 'teacher' or booking.teacher.user != request.user:
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            booking.status = 'confirmed'
            booking.save()
            
            serializer = BookingSerializer(booking)
            return Response(serializer.data)
        
        except Booking.DoesNotExist:
            return Response(
                {'error': 'Réservation non trouvée'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class CancelBookingView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, pk):
        try:
            booking = Booking.objects.get(id=pk)
            user = request.user
            
            # Vérifier les permissions
            if (user.role == 'parent' and booking.parent.user == user) or \
               (user.role == 'teacher' and booking.teacher.user == user) or \
               (user.role == 'admin'):
                
                booking.status = 'cancelled'
                booking.save()
                
                serializer = BookingSerializer(booking)
                return Response(serializer.data)
            else:
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
        
        except Booking.DoesNotExist:
            return Response(
                {'error': 'Réservation non trouvée'}, 
                status=status.HTTP_404_NOT_FOUND
            )