from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PlanetViewSet, BookingViewSet

router = DefaultRouter()
router.register(r'planets', PlanetViewSet, basename='planet')
router.register(r'bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
]