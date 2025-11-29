# payments/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import Payment, PaymentHistory, Review, Report, UserBlock, Notification
from .serializers import (
    PaymentSerializer, PaymentCreateSerializer, PaymentHistorySerializer,
    ReviewSerializer, ReviewCreateSerializer, ReportSerializer, ReportCreateSerializer,
    UserBlockSerializer, NotificationSerializer, MarkNotificationsReadSerializer
)
from booking.models import Booking

class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Payment.objects.filter(booking__parent__user=user)
        elif user.role == 'teacher':
            return Payment.objects.filter(booking__teacher__user=user)
        elif user.role == 'admin':
            return Payment.objects.all()
        return Payment.objects.none()
    
    def get_serializer_class(self):
        if self.action in ['create']:
            return PaymentCreateSerializer
        return PaymentSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Review.objects.filter(parent__user=user)
        elif user.role == 'teacher':
            return Review.objects.filter(teacher__user=user)
        elif user.role == 'admin':
            return Review.objects.all()
        return Review.objects.filter(is_approved=True)
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return ReviewCreateSerializer
        return ReviewSerializer
    
    def perform_create(self, serializer):
        if self.request.user.role == 'parent':
            parent_profile = self.request.user.parentprofile
            serializer.save(parent=parent_profile)

class ReportViewSet(viewsets.ModelViewSet):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Report.objects.all()
        return Report.objects.filter(reporter=user)
    
    def get_serializer_class(self):
        if self.action in ['create']:
            return ReportCreateSerializer
        return ReportSerializer
    
    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

class UserBlockViewSet(viewsets.ModelViewSet):
    serializer_class = UserBlockSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return UserBlock.objects.filter(blocker=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(blocker=self.request.user)

class InitiatePaymentView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, booking_id):
        try:
            booking = Booking.objects.get(id=booking_id)
            
            if booking.parent.user != request.user:
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            if booking.status != 'confirmed':
                return Response(
                    {'error': 'La réservation doit être confirmée avant paiement'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Vérifier si un paiement existe déjà
            if hasattr(booking, 'payment'):
                return Response(
                    {'error': 'Un paiement existe déjà pour cette réservation'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            payment_method = request.data.get('payment_method')
            payment = Payment.objects.create(
                booking=booking,
                amount=booking.agreed_price,
                payment_method=payment_method,
                transaction_id=f"TX{timezone.now().strftime('%Y%m%d%H%M%S')}{booking.id}"
            )
            
            serializer = PaymentSerializer(payment)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        except Booking.DoesNotExist:
            return Response(
                {'error': 'Réservation non trouvée'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class ConfirmPaymentView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        payment_id = request.data.get('payment_id')
        transaction_status = request.data.get('status')
        
        try:
            payment = Payment.objects.get(id=payment_id)
            
            if payment.booking.parent.user != request.user and request.user.role != 'admin':
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            payment.status = transaction_status
            if transaction_status == 'completed':
                payment.paid_at = timezone.now()
                # Marquer la réservation comme complétée
                payment.booking.status = 'completed'
                payment.booking.save()
            
            payment.save()
            
            # Ajouter à l'historique
            PaymentHistory.objects.create(
                payment=payment,
                status=transaction_status,
                notes=f"Paiement {transaction_status}"
            )
            
            serializer = PaymentSerializer(payment)
            return Response(serializer.data)
        
        except Payment.DoesNotExist:
            return Response(
                {'error': 'Paiement non trouvé'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class MyReviewsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        user = request.user
        if user.role == 'parent':
            reviews = Review.objects.filter(parent__user=user)
        elif user.role == 'teacher':
            reviews = Review.objects.filter(teacher__user=user)
        else:
            reviews = Review.objects.none()
        
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

class TeacherReviewsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, teacher_id):
        reviews = Review.objects.filter(teacher_id=teacher_id, is_approved=True)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

class NotificationListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data)

class MarkNotificationsReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = MarkNotificationsReadSerializer(data=request.data)
        if serializer.is_valid():
            notification_ids = serializer.validated_data['notification_ids']
            Notification.objects.filter(
                id__in=notification_ids, 
                user=request.user
            ).update(is_read=True)
            return Response({'message': 'Notifications marquées comme lues'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class paymentHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PaymentHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return PaymentHistory.objects.filter(payment__booking__parent__user=user)
        elif user.role == 'teacher':
            return PaymentHistory.objects.filter(payment__booking__teacher__user=user)
        elif user.role == 'admin':
            return PaymentHistory.objects.all()
        return PaymentHistory.objects.none()