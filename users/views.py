"""
Views para autenticação e gerenciamento de usuários.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, extend_schema_view

from .models import User
from .serializers import (
    UserRegistrationSerializer,
    UserSerializer,
    UserUpdateSerializer
)


@extend_schema_view(
    post=extend_schema(
        tags=['auth'],
        summary='Registrar novo usuário',
        description='Cria uma nova conta de usuário no sistema'
    )
)
class RegisterView(generics.CreateAPIView):
    """
    View para registro de novos usuários.
    Endpoint público que não requer autenticação.
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        """Cria usuário e retorna tokens JWT."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Gera tokens JWT
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            },
            'message': 'Usuário registrado com sucesso!'
        }, status=status.HTTP_201_CREATED)


@extend_schema_view(
    post=extend_schema(
        tags=['auth'],
        summary='Logout do usuário',
        description='Invalida o refresh token do usuário'
    )
)
class LogoutView(APIView):
    """
    View para logout de usuários.
    Adiciona o refresh token à blacklist.
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """Invalida o refresh token."""
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response(
                    {'error': 'Refresh token é obrigatório'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response(
                {'message': 'Logout realizado com sucesso'},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


@extend_schema_view(
    get=extend_schema(
        tags=['auth'],
        summary='Obter perfil do usuário',
        description='Retorna os dados do usuário autenticado'
    ),
    put=extend_schema(
        tags=['auth'],
        summary='Atualizar perfil do usuário',
        description='Atualiza os dados do usuário autenticado'
    ),
    patch=extend_schema(
        tags=['auth'],
        summary='Atualizar perfil parcialmente',
        description='Atualiza parcialmente os dados do usuário autenticado'
    )
)
class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    View para visualização e atualização do perfil do usuário.
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        """Retorna o serializer apropriado."""
        if self.request.method in ['PUT', 'PATCH']:
            return UserUpdateSerializer
        return UserSerializer
    
    def get_object(self):
        """Retorna o usuário autenticado."""
        return self.request.user

