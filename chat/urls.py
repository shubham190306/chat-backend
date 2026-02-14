from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RoomViewSet, MessageViewSet, PresenceViewSet, UserViewSet

router = DefaultRouter()
router.register(r'rooms', RoomViewSet)
router.register(r'messages', MessageViewSet)
router.register(r'users', UserViewSet)
router.register(r'presence', PresenceViewSet, basename='presence')

urlpatterns = [
    path('', include(router.urls)),
]
