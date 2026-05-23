from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Planet(models.Model):
    name = models.CharField(max_length=100, unique=True)
    distance_from_earth = models.CharField(max_length=50)
    description = models.TextField()
    price_per_ticket = models.DecimalField(max_digits=12, decimal_places=2)
    capacity = models.IntegerField(default=10)

    image = models.ImageField(upload_to='planets/', blank=True, null=True)
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    planet = models.ForeignKey(Planet, on_delete=models.CASCADE, related_name='bookings')
    booked_at = models.DateTimeField(auto_now_add=True)
    tickets_count = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} -> {self.planet.name} ({self.tickets_count} ta chipta)"