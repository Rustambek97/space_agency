from rest_framework import serializers
from .models import Planet, Booking


class PlanetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Planet
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')  # Foydalanuvchi nomini avtomatik ulaymiz

    class Meta:
        model = Booking
        fields = ['id', 'user', 'planet', 'booked_at', 'tickets_count']

    def validate(self, data):
        # Sayyorada bo'sh joy borligini tekshiramiz
        planet = data['planet']
        requested_tickets = data['tickets_count']

        # Hozirgacha olingan chiptalar sonini hisoblaymiz
        total_booked = sum(b.tickets_count for b in planet.bookings.all())

        if total_booked + requested_tickets > planet.capacity:
            raise serializers.ValidationError(
                f"Uzr, {planet.name} kemasida yetarli joy yo'q. Bo'sh joylar soni: {planet.capacity - total_booked} ta."
            )
        return data

from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'first_name', 'last_name', 'email')

    def create(self, validated_data):
        # Foydalanuvchini parolini shifrlab yaratish funktsiyasi
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            email=validated_data.get('email', '')
        )
        return user