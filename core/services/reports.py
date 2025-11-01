"""
Serviço de relatórios financeiros.
Fornece resumos e agregações de transações por período.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Q, Count
from django.db.models.functions import TruncMonth
from datetime import datetime
from decimal import Decimal
from drf_spectacular.utils import extend_schema, OpenApiParameter

from core.models import Transaction


class ReportView(APIView):
    """
    View para geração de relatórios financeiros.
    
    Retorna:
    - Total de entradas
    - Total de saídas
    - Saldo (entradas - saídas)
    - Totais por categoria
    - Resumo mensal (quando aplicável)
    """
    permission_classes = [IsAuthenticated]
    
    @extend_schema(
        tags=['reports'],
        summary='Resumo financeiro',
        description='Retorna um resumo completo das transações do usuário com totais, saldo e resumo por categoria',
        parameters=[
            OpenApiParameter(name='date_from', type=str, description='Data inicial (YYYY-MM-DD)', required=False),
            OpenApiParameter(name='date_to', type=str, description='Data final (YYYY-MM-DD)', required=False),
            OpenApiParameter(name='month', type=str, description='Filtrar por mês (formato: YYYY-MM)', required=False),
        ]
    )
    def get(self, request):
        """
        Gera o relatório financeiro com base nos filtros fornecidos.
        """
        # Base queryset: transações do usuário autenticado
        queryset = Transaction.objects.filter(user=request.user)
        
        # Aplicar filtros de data
        date_from = request.query_params.get('date_from')
        date_to = request.query_params.get('date_to')
        month = request.query_params.get('month')
        
        if month:
            # Filtro por mês específico (formato: YYYY-MM)
            try:
                year, month_num = map(int, month.split('-'))
                queryset = queryset.filter(date__year=year, date__month=month_num)
                period_label = f"{month_num:02d}/{year}"
            except (ValueError, AttributeError):
                period_label = "Todos os períodos"
        else:
            period_label = "Todos os períodos"
            
            if date_from:
                try:
                    queryset = queryset.filter(date__gte=datetime.fromisoformat(date_from).date())
                    period_label = f"A partir de {date_from}"
                except ValueError:
                    pass
            
            if date_to:
                try:
                    queryset = queryset.filter(date__lte=datetime.fromisoformat(date_to).date())
                    if period_label != "Todos os períodos":
                        period_label += f" até {date_to}"
                    else:
                        period_label = f"Até {date_to}"
                except ValueError:
                    pass
        
        # Calcular totais gerais
        totals = queryset.aggregate(
            total_entrada=Sum('amount', filter=Q(type='entrada')),
            total_saida=Sum('amount', filter=Q(type='saida')),
            total_transactions=Count('id'),
            total_entradas_count=Count('id', filter=Q(type='entrada')),
            total_saidas_count=Count('id', filter=Q(type='saida')),
        )
        
        total_entrada = totals['total_entrada'] or Decimal('0.00')
        total_saida = totals['total_saida'] or Decimal('0.00')
        saldo = total_entrada - total_saida
        
        # Totais por categoria
        categories_summary = queryset.values(
            'category__id',
            'category__name',
            'type'
        ).annotate(
            total=Sum('amount'),
            count=Count('id')
        ).order_by('type', '-total')
        
        # Organizar por tipo
        entradas_por_categoria = []
        saidas_por_categoria = []
        
        for cat in categories_summary:
            cat_data = {
                'categoria_id': cat['category__id'],
                'categoria_nome': cat['category__name'],
                'total': f"{cat['total']:.2f}",
                'quantidade': cat['count']
            }
            
            if cat['type'] == 'entrada':
                entradas_por_categoria.append(cat_data)
            else:
                saidas_por_categoria.append(cat_data)
        
        # Montar resposta
        return Response({
            'periodo': period_label,
            'resumo_geral': {
                'total_entradas': f"{total_entrada:.2f}",
                'total_saidas': f"{total_saida:.2f}",
                'saldo': f"{saldo:.2f}",
                'total_transacoes': totals['total_transactions'],
                'quantidade_entradas': totals['total_entradas_count'],
                'quantidade_saidas': totals['total_saidas_count'],
            },
            'por_categoria': {
                'entradas': entradas_por_categoria,
                'saidas': saidas_por_categoria,
            }
        })
