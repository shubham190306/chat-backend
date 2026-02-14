from rest_framework import viewsets, status, permissions, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .models import Room, Message, UserPresence
from .serializers import RoomSerializer, MessageSerializer, UserPresenceSerializer, UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.chat_rooms.all()

    def perform_create(self, serializer):
        # Participants are already in serializer.validated_data['participants']
        # but we ensure the creator is always added.
        room = serializer.save()
        room.participants.add(self.request.user)

    @action(detail=True, methods=['get'])
    def messages(self, request, pk=None):
        room = self.get_object()
        messages = room.messages.all().order_by('timestamp')
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        room = serializer.validated_data['room']
        if self.request.user not in room.participants.all():
            raise serializers.ValidationError("You are not a participant in this room.")
        serializer.save(sender=self.request.user)

class PresenceViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], url_path='update')
    def update_status(self, request):
        presence, created = UserPresence.objects.get_or_create(user=request.user)
        # Handle both boolean and string input for is_online
        is_online = request.data.get('is_online')
        if is_online is not None:
            presence.is_online = str(is_online).lower() in ['true', '1', 't', 'y', 'yes']
        else:
            presence.is_online = True # Default to online if update is called
        presence.save()
        serializer = UserPresenceSerializer(presence)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='online')
    def online_users(self, request):
        online_presences = UserPresence.objects.filter(is_online=True)
        serializer = UserPresenceSerializer(online_presences, many=True)
        return Response(serializer.data)
