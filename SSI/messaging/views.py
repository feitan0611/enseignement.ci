# messaging/views.py
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from django.utils import timezone
from .models import Conversation, Message, PriceNegotiation
from accounts.models import TeacherProfile
from .serializers import (
    ConversationSerializer, MessageSerializer, MessageCreateSerializer,
    PriceNegotiationSerializer, PriceNegotiationCreateSerializer
)

class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Conversation.objects.filter(parent__user=user)
        elif user.role == 'teacher':
            return Conversation.objects.filter(teacher__user=user)
        elif user.role == 'admin':
            return Conversation.objects.all()
        return Conversation.objects.none()
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        conversation = self.get_object()
        # Marquer tous les messages non lus comme lus
        messages = conversation.messages.filter(is_read=False).exclude(sender=request.user)
        messages.update(is_read=True)
        return Response({'message': 'Messages marqués comme lus'})

class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return Message.objects.filter(conversation__parent__user=user)
        elif user.role == 'teacher':
            return Message.objects.filter(conversation__teacher__user=user)
        elif user.role == 'admin':
            return Message.objects.all()
        return Message.objects.none()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return MessageCreateSerializer
        return MessageSerializer
    
    def perform_create(self, serializer):
        conversation = serializer.validated_data['conversation']
        # Vérifier que l'utilisateur fait partie de la conversation
        user = self.request.user
        if user.role == 'parent' and conversation.parent.user != user:
            raise permissions.PermissionDenied("Vous n'êtes pas autorisé à envoyer un message dans cette conversation")
        if user.role == 'teacher' and conversation.teacher.user != user:
            raise permissions.PermissionDenied("Vous n'êtes pas autorisé à envoyer un message dans cette conversation")
        
        serializer.save(sender=user)

class ConversationMessagesView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, conversation_id):
        try:
            conversation = Conversation.objects.get(id=conversation_id)
            
            # Vérifier l'accès
            user = request.user
            if user.role == 'parent' and conversation.parent.user != user:
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            if user.role == 'teacher' and conversation.teacher.user != user:
                return Response(
                    {'error': 'Accès non autorisé'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            messages = conversation.messages.all().order_by('timestamp')
            serializer = MessageSerializer(messages, many=True)
            return Response(serializer.data)
        except Conversation.DoesNotExist:
            return Response(
                {'error': 'Conversation non trouvée'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class StartConversationView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        if request.user.role != 'parent':
            return Response(
                {'error': 'Seuls les parents peuvent initier une conversation'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        teacher_id = request.data.get('teacher_id')
        subject = request.data.get('subject', 'Demande de soutien scolaire')
        
        try:
            teacher = TeacherProfile.objects.get(id=teacher_id)
            parent = request.user.parentprofile
            
            # Vérifier si une conversation existe déjà
            conversation, created = Conversation.objects.get_or_create(
                parent=parent,
                teacher=teacher,
                defaults={'subject': subject}
            )
            
            serializer = ConversationSerializer(conversation, context={'request': request})
            return Response(serializer.data, 
                          status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
        
        except TeacherProfile.DoesNotExist:
            return Response(
                {'error': 'Enseignant non trouvé'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class PriceNegotiationViewSet(viewsets.ModelViewSet):
    serializer_class = PriceNegotiationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'parent':
            return PriceNegotiation.objects.filter(conversation__parent__user=user)
        elif user.role == 'teacher':
            return PriceNegotiation.objects.filter(conversation__teacher__user=user)
        elif user.role == 'admin':
            return PriceNegotiation.objects.all()
        return PriceNegotiation.objects.none()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return PriceNegotiationCreateSerializer
        return PriceNegotiationSerializer
    
    def perform_create(self, serializer):
        conversation = serializer.validated_data['conversation']
        user = self.request.user
        
        # Vérifier l'accès
        if user.role == 'parent' and conversation.parent.user != user:
            raise permissions.PermissionDenied("Accès non autorisé")
        if user.role == 'teacher' and conversation.teacher.user != user:
            raise permissions.PermissionDenied("Accès non autorisé")
        
        serializer.save(proposed_by=user)
    
    @action(detail=True, methods=['post'])
    def respond(self, request, pk=None):
        negotiation = self.get_object()
        action_type = request.data.get('action')  # accept, reject, counter
        counter_price = request.data.get('counter_price')
        
        user = request.user
        if user.role != 'teacher' or negotiation.conversation.teacher.user != user:
            return Response(
                {'error': 'Seul l\'enseignant peut répondre à la négociation'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        if action_type == 'accept':
            negotiation.status = 'accepted'
            negotiation.finalized_at = timezone.now()
        elif action_type == 'reject':
            negotiation.status = 'rejected'
            negotiation.finalized_at = timezone.now()
        elif action_type == 'counter' and counter_price:
            negotiation.status = 'counter'
            negotiation.counter_price = counter_price
        else:
            return Response(
                {'error': 'Action invalide'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        negotiation.save()
        serializer = self.get_serializer(negotiation)
        return Response(serializer.data)