"""
Testes para models, serializers e views do core.
"""
import pytest
from decimal import Decimal
from datetime import date, timedelta
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

from core.models import Category, Transaction

User = get_user_model()


@pytest.fixture
def api_client():
    """Fixture para cliente API."""
    return APIClient()


@pytest.fixture
def user(db):
    """Fixture para criar usuário."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='TestPass123!'
    )


@pytest.fixture
def other_user(db):
    """Fixture para criar outro usuário."""
    return User.objects.create_user(
        username='otheruser',
        email='other@example.com',
        password='TestPass123!'
    )


@pytest.fixture
def category_entrada(user):
    """Fixture para criar categoria de entrada."""
    return Category.objects.create(
        user=user,
        name='Salário',
        type='entrada'
    )


@pytest.fixture
def category_saida(user):
    """Fixture para criar categoria de saída."""
    return Category.objects.create(
        user=user,
        name='Alimentação',
        type='saida'
    )


@pytest.mark.django_db
class TestCategoryModel:
    """Testes para o modelo Category."""
    
    def test_create_category(self, user):
        """Teste criação de categoria."""
        category = Category.objects.create(
            user=user,
            name='Salário',
            type='entrada',
            description='Renda mensal'
        )
        
        assert category.id is not None
        assert category.name == 'Salário'
        assert category.type == 'entrada'
        assert str(category) == 'Salário (Entrada)'
    
    def test_category_unique_constraint(self, user, category_entrada):
        """Teste constraint de unicidade."""
        with pytest.raises(Exception):  # IntegrityError
            Category.objects.create(
                user=user,
                name='Salário',
                type='entrada'
            )


@pytest.mark.django_db
class TestTransactionModel:
    """Testes para o modelo Transaction."""
    
    def test_create_transaction(self, user, category_entrada):
        """Teste criação de transação."""
        transaction = Transaction.objects.create(
            user=user,
            category=category_entrada,
            type='entrada',
            amount=Decimal('1500.00'),
            date=date.today(),
            description='Salário de novembro'
        )
        
        assert transaction.id is not None
        assert transaction.amount == Decimal('1500.00')
        assert transaction.type == 'entrada'
    
    def test_transaction_type_category_mismatch(self, user, category_entrada):
        """Teste validação de tipo incompatível."""
        with pytest.raises(Exception):  # ValidationError
            Transaction.objects.create(
                user=user,
                category=category_entrada,
                type='saida',  # Categoria é entrada
                amount=Decimal('100.00'),
                date=date.today()
            )


@pytest.mark.django_db
class TestCategoryAPI:
    """Testes para API de categorias."""
    
    def test_list_categories_authenticated(self, api_client, user, category_entrada):
        """Teste listar categorias autenticado."""
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/categories/')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
    
    def test_list_categories_unauthenticated(self, api_client):
        """Teste listar categorias sem autenticação."""
        response = api_client.get('/api/v1/categories/')
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
    
    def test_create_category(self, api_client, user):
        """Teste criar categoria."""
        api_client.force_authenticate(user=user)
        data = {
            'name': 'Nova Categoria',
            'type': 'entrada',
            'description': 'Descrição'
        }
        response = api_client.post('/api/v1/categories/', data, format='json')
        
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == 'Nova Categoria'
    
    def test_filter_categories_by_type(self, api_client, user, category_entrada, category_saida):
        """Teste filtrar categorias por tipo."""
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/categories/?type=entrada')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['type'] == 'entrada'
    
    def test_user_cannot_see_other_user_categories(self, api_client, user, other_user, category_entrada):
        """Teste isolamento de dados entre usuários."""
        api_client.force_authenticate(user=other_user)
        response = api_client.get('/api/v1/categories/')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 0


@pytest.mark.django_db
class TestTransactionAPI:
    """Testes para API de transações."""
    
    def test_list_transactions(self, api_client, user, category_entrada):
        """Teste listar transações."""
        Transaction.objects.create(
            user=user,
            category=category_entrada,
            type='entrada',
            amount=Decimal('1000.00'),
            date=date.today()
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/transactions/')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
    
    def test_create_transaction(self, api_client, user, category_saida):
        """Teste criar transação."""
        api_client.force_authenticate(user=user)
        data = {
            'category': category_saida.id,
            'type': 'saida',
            'amount': '150.00',
            'date': str(date.today()),
            'description': 'Compras'
        }
        response = api_client.post('/api/v1/transactions/', data, format='json')
        
        assert response.status_code == status.HTTP_201_CREATED
        assert Decimal(response.data['amount']) == Decimal('150.00')
    
    def test_filter_transactions_by_type(self, api_client, user, category_entrada, category_saida):
        """Teste filtrar transações por tipo."""
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('1000.00'), date=date.today()
        )
        Transaction.objects.create(
            user=user, category=category_saida, type='saida',
            amount=Decimal('200.00'), date=date.today()
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/transactions/?type=saida')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['type'] == 'saida'
    
    def test_filter_transactions_by_date(self, api_client, user, category_entrada):
        """Teste filtrar transações por data."""
        today = date.today()
        yesterday = today - timedelta(days=1)
        
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('1000.00'), date=yesterday
        )
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('1500.00'), date=today
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get(f'/api/v1/transactions/?date_from={today}')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
    
    def test_transaction_stats(self, api_client, user, category_entrada, category_saida):
        """Teste endpoint de estatísticas."""
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('3000.00'), date=date.today()
        )
        Transaction.objects.create(
            user=user, category=category_saida, type='saida',
            amount=Decimal('800.00'), date=date.today()
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/transactions/stats/')
        
        assert response.status_code == status.HTTP_200_OK
        assert Decimal(response.data['total_entradas']) == Decimal('3000.00')
        assert Decimal(response.data['total_saidas']) == Decimal('800.00')
        assert Decimal(response.data['saldo']) == Decimal('2200.00')


@pytest.mark.django_db
class TestReportsAPI:
    """Testes para API de relatórios."""
    
    def test_summary_report(self, api_client, user, category_entrada, category_saida):
        """Teste relatório resumido."""
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('5000.00'), date=date.today()
        )
        Transaction.objects.create(
            user=user, category=category_saida, type='saida',
            amount=Decimal('1200.00'), date=date.today()
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/reports/summary/')
        
        assert response.status_code == status.HTTP_200_OK
        assert 'resumo_geral' in response.data
        assert 'por_categoria' in response.data
        assert Decimal(response.data['resumo_geral']['saldo']) == Decimal('3800.00')
    
    def test_summary_report_by_month(self, api_client, user, category_entrada):
        """Teste relatório por mês específico."""
        Transaction.objects.create(
            user=user, category=category_entrada, type='entrada',
            amount=Decimal('2000.00'), date=date(2024, 11, 15)
        )
        
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/v1/reports/summary/?month=2024-11')
        
        assert response.status_code == status.HTTP_200_OK
        assert '11/2024' in response.data['periodo']
