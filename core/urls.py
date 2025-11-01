"""
URLs do app core para categorias e transações.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, TransactionViewSet
from .services.reports import ReportView

app_name = 'core'

# Configuração do router para os ViewSets
router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    # Endpoints de categorias e transações (via router)
    path('', include(router.urls)),
    
    # Endpoint de relatórios
    path('reports/summary/', ReportView.as_view(), name='report-summary'),
]
