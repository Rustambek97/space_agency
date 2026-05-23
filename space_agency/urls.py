from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import PlanetViewSet, BookingViewSet, RegisterView

router = DefaultRouter()
router.register(r'planets', PlanetViewSet, basename='planet')
router.register(r'bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),

    # 1. Ro'yxatdan o'tish (POST /api/auth/register/)
    path('auth/register/', RegisterView.as_view(), name='auth_register'),

    # 2. Login qilish va Token olish (POST /api/auth/login/)
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    # 3. Token muddatini yangilash (POST /api/auth/token/refresh/)
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]