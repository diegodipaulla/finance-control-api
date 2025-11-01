"""
Testes para autenticação e gerenciamento de usuários.
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

User = get_user_model()


@pytest.fixture
def api_client():
    """Fixture para cliente API."""
    return APIClient()


@pytest.fixture
def user_data():
    """Fixture com dados válidos de usuário."""
    return {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'TestPass123!',
        'password_confirm': 'TestPass123!',
        'first_name': 'Test',
        'last_name': 'User'
    }


@pytest.fixture
def create_user(db):
    """Fixture para criar usuário."""
    def make_user(**kwargs):
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPass123!',
        }
        data.update(kwargs)
        password = data.pop('password')
        user = User.objects.create_user(**data)
        user.set_password(password)
        user.save()
        return user
    return make_user


@pytest.mark.django_db
class TestUserRegistration:
    """Testes para registro de usuários."""
    
    def test_register_user_success(self, api_client, user_data):
        """Teste registro de usuário com sucesso."""
        response = api_client.post('/api/v1/auth/register/', user_data, format='json')
        
        assert response.status_code == status.HTTP_201_CREATED
        assert 'user' in response.data
        assert 'tokens' in response.data
        assert response.data['user']['username'] == user_data['username']
        assert response.data['user']['email'] == user_data['email']
        assert 'access' in response.data['tokens']
        assert 'refresh' in response.data['tokens']
    
    def test_register_user_password_mismatch(self, api_client, user_data):
        """Teste registro com senhas diferentes."""
        user_data['password_confirm'] = 'DifferentPassword123!'
        response = api_client.post('/api/v1/auth/register/', user_data, format='json')
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'password_confirm' in response.data
    
    def test_register_user_duplicate_email(self, api_client, user_data, create_user):
        """Teste registro com email duplicado."""
        create_user(email=user_data['email'])
        response = api_client.post('/api/v1/auth/register/', user_data, format='json')
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'email' in response.data
    
    def test_register_user_invalid_email(self, api_client, user_data):
        """Teste registro com email inválido."""
        user_data['email'] = 'invalid-email'
        response = api_client.post('/api/v1/auth/register/', user_data, format='json')
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestUserAuthentication:
    """Testes para autenticação de usuários."""
    
    def test_login_success(self, api_client, create_user):
        """Teste login com sucesso."""
        user = create_user()
        response = api_client.post('/api/v1/auth/login/', {
            'username': user.username,
            'password': 'TestPass123!'
        }, format='json')
        
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data
    
    def test_login_wrong_password(self, api_client, create_user):
        """Teste login com senha incorreta."""
        user = create_user()
        response = api_client.post('/api/v1/auth/login/', {
            'username': user.username,
            'password': 'WrongPassword'
        }, format='json')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_login_nonexistent_user(self, api_client):
        """Teste login com usuário inexistente."""
        response = api_client.post('/api/v1/auth/login/', {
            'username': 'nonexistent',
            'password': 'SomePassword'
        }, format='json')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestUserProfile:
    """Testes para perfil de usuário."""
    
    def test_get_profile_authenticated(self, api_client, create_user):
        """Teste obter perfil autenticado."""
        user = create_user()
        api_client.force_authenticate(user=user)
        
        response = api_client.get('/api/v1/auth/profile/')
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['username'] == user.username
        assert response.data['email'] == user.email
    
    def test_get_profile_unauthenticated(self, api_client):
        """Teste obter perfil sem autenticação."""
        response = api_client.get('/api/v1/auth/profile/')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_update_profile(self, api_client, create_user):
        """Teste atualizar perfil."""
        user = create_user()
        api_client.force_authenticate(user=user)
        
        update_data = {
            'first_name': 'Updated',
            'last_name': 'Name',
            'email': 'updated@example.com'
        }
        response = api_client.patch('/api/v1/auth/profile/', update_data, format='json')
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['first_name'] == 'Updated'
        assert response.data['last_name'] == 'Name'
        assert response.data['email'] == 'updated@example.com'
