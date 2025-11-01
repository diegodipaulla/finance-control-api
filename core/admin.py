"""
Admin configuration for core app.
"""
from django.contrib import admin
from .models import Category, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Configuração do admin para o modelo Category.
    """
    list_display = ('name', 'type', 'user', 'created_at')
    list_filter = ('type', 'created_at')
    search_fields = ('name', 'user__username', 'user__email')
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('user', 'name', 'type', 'description')
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    """
    Configuração do admin para o modelo Transaction.
    """
    list_display = ('date', 'type', 'amount', 'category', 'user', 'created_at')
    list_filter = ('type', 'date', 'category', 'created_at')
    search_fields = ('description', 'user__username', 'category__name')
    ordering = ('-date', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('user', 'category', 'type', 'amount', 'date')
        }),
        ('Detalhes', {
            'fields': ('description',)
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

