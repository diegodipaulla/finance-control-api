"""
URLs do app users para autenticação e gerenciamento de usuários.
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import RegisterView, LogoutView, UserProfileView

app_name = 'users'

urlpatterns = [
    # Autenticação JWT
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    
    # Perfil do usuário
    path('auth/profile/', UserProfileView.as_view(), name='profile'),
]
