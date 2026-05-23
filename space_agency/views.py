from rest_framework import viewsets, permissions
from .models import Planet, Booking
from .serializers import PlanetSerializer, BookingSerializer
# Create your views here.

class PlanetViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Hamma sayyoralarni ko'ra oladi (GET),
    lekin faqat administratorlar yangi sayyora qo'sha oladi.
    """
    queryset = Planet.objects.all()
    serializer_class = PlanetSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class BookingViewSet(viewsets.ModelViewSet):
    """
    Faqat tizimdan o'tgan foydalanuvchilar joy band qila oladi.
    Foydalanuvchilar faqat o'zlarining buyurtmalarini ko'rishadi.
    """
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Foydalanuvchi faqat o'ziga tegishli buyurtmalarni ko'rishi uchun filtr
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Buyurtma yaratilayotganda, uni yuborgan foydalanuvchini avtomatik biriktiramiz
        serializer.save(user=self.request.user)

from rest_framework import generics
from django.contrib.auth.models import User
from .serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny] # Hamma ro'yxatdan o'ta oladi
    serializer_class = RegisterSerializer