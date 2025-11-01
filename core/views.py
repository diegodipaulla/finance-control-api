"""
Views para os modelos do app core (Category e Transaction).
Utiliza ModelViewSet para CRUD completo com filtros por usuário.
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Q, Count
from django.db.models.functions import TruncMonth
from datetime import datetime, date
from decimal import Decimal
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter

from .models import Category, Transaction
from .serializers import CategorySerializer, TransactionSerializer, TransactionListSerializer


@extend_schema_view(
    list=extend_schema(tags=['categories'], summary='Listar categorias'),
    create=extend_schema(tags=['categories'], summary='Criar categoria'),
    retrieve=extend_schema(tags=['categories'], summary='Detalhar categoria'),
    update=extend_schema(tags=['categories'], summary='Atualizar categoria'),
    partial_update=extend_schema(tags=['categories'], summary='Atualizar categoria parcialmente'),
    destroy=extend_schema(tags=['categories'], summary='Deletar categoria'),
)
class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciamento de categorias.
    
    Permite CRUD completo de categorias, com filtros por tipo.
    Todas as operações são restritas ao usuário autenticado.
    """
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'type', 'created_at']
    ordering = ['name']
    
    def get_queryset(self):
        """Retorna apenas as categorias do usuário autenticado."""
        queryset = Category.objects.filter(user=self.request.user)
        
        # Filtro por tipo (entrada/saida)
        type_filter = self.request.query_params.get('type')
        if type_filter in ['entrada', 'saida']:
            queryset = queryset.filter(type=type_filter)
        
        return queryset.select_related('user')
    
    def perform_destroy(self, instance):
        """
        Impede a exclusão de categorias com transações associadas.
        """
        if instance.transactions.exists():
            from rest_framework.exceptions import ValidationError
            raise ValidationError(
                "Não é possível deletar uma categoria que possui transações associadas."
            )
        instance.delete()


@extend_schema_view(
    list=extend_schema(tags=['transactions'], summary='Listar transações'),
    create=extend_schema(tags=['transactions'], summary='Criar transação'),
    retrieve=extend_schema(tags=['transactions'], summary='Detalhar transação'),
    update=extend_schema(tags=['transactions'], summary='Atualizar transação'),
    partial_update=extend_schema(tags=['transactions'], summary='Atualizar transação parcialmente'),
    destroy=extend_schema(tags=['transactions'], summary='Deletar transação'),
)
class TransactionViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciamento de transações.
    
    Permite CRUD completo de transações, com filtros por:
    - tipo (entrada/saida)
    - categoria
    - período de datas
    - busca por descrição
    
    Todas as operações são restritas ao usuário autenticado.
    """
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['description', 'category__name']
    ordering_fields = ['date', 'amount', 'created_at']
    ordering = ['-date', '-created_at']
    
    def get_serializer_class(self):
        """Retorna o serializer apropriado para cada ação."""
        if self.action == 'list':
            return TransactionListSerializer
        return TransactionSerializer
    
    def get_queryset(self):
        """Retorna apenas as transações do usuário autenticado com filtros."""
        queryset = Transaction.objects.filter(user=self.request.user)
        
        # Filtro por tipo (entrada/saida)
        type_filter = self.request.query_params.get('type')
        if type_filter in ['entrada', 'saida']:
            queryset = queryset.filter(type=type_filter)
        
        # Filtro por categoria
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        # Filtro por data inicial
        date_from = self.request.query_params.get('date_from')
        if date_from:
            try:
                queryset = queryset.filter(date__gte=datetime.fromisoformat(date_from).date())
            except ValueError:
                pass
        
        # Filtro por data final
        date_to = self.request.query_params.get('date_to')
        if date_to:
            try:
                queryset = queryset.filter(date__lte=datetime.fromisoformat(date_to).date())
            except ValueError:
                pass
        
        # Filtro por mês/ano (formato: YYYY-MM)
        month = self.request.query_params.get('month')
        if month:
            try:
                year, month_num = map(int, month.split('-'))
                queryset = queryset.filter(date__year=year, date__month=month_num)
            except (ValueError, AttributeError):
                pass
        
        return queryset.select_related('category', 'user')
    
    @extend_schema(
        tags=['transactions'],
        summary='Estatísticas de transações',
        description='Retorna estatísticas agregadas das transações do usuário',
        parameters=[
            OpenApiParameter(name='date_from', type=str, description='Data inicial (YYYY-MM-DD)'),
            OpenApiParameter(name='date_to', type=str, description='Data final (YYYY-MM-DD)'),
        ]
    )
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Retorna estatísticas das transações.
        """
        queryset = self.get_queryset()
        
        # Agregar totais
        totals = queryset.aggregate(
            total_entrada=Sum('amount', filter=Q(type='entrada')),
            total_saida=Sum('amount', filter=Q(type='saida')),
            total_transactions=Count('id')
        )
        
        total_entrada = totals['total_entrada'] or Decimal('0.00')
        total_saida = totals['total_saida'] or Decimal('0.00')
        saldo = total_entrada - total_saida
        
        return Response({
            'total_entradas': f"{total_entrada:.2f}",
            'total_saidas': f"{total_saida:.2f}",
            'saldo': f"{saldo:.2f}",
            'total_transacoes': totals['total_transactions']
        })

