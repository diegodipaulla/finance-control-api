"""
Modelos principais do sistema Finance Control.
Inclui Category (categorias de transações) e Transaction (transações financeiras).
"""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal


class Category(models.Model):
    """
    Modelo para categorias de transações financeiras.
    Cada categoria pertence a um usuário e pode ser de entrada ou saída.
    """
    TYPE_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='categories',
        verbose_name='Usuário'
    )
    name = models.CharField('Nome', max_length=100)
    type = models.CharField('Tipo', max_length=10, choices=TYPE_CHOICES)
    description = models.TextField('Descrição', blank=True, null=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['name']
        unique_together = ['user', 'name', 'type']  # Evita duplicatas por usuário
        indexes = [
            models.Index(fields=['user', 'type']),
        ]
    
    def __str__(self) -> str:
        return f"{self.name} ({self.get_type_display()})"


class Transaction(models.Model):
    """
    Modelo para transações financeiras (entradas e saídas).
    Cada transação pertence a um usuário e uma categoria.
    """
    TYPE_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transactions',
        verbose_name='Usuário'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,  # Não permite deletar categoria com transações
        related_name='transactions',
        verbose_name='Categoria'
    )
    type = models.CharField('Tipo', max_length=10, choices=TYPE_CHOICES)
    amount = models.DecimalField(
        'Valor',
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    description = models.TextField('Descrição', blank=True, null=True)
    date = models.DateField('Data', help_text='Data da transação')
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Transação'
        verbose_name_plural = 'Transações'
        ordering = ['-date', '-created_at']
        indexes = [
            models.Index(fields=['user', 'date']),
            models.Index(fields=['user', 'type']),
            models.Index(fields=['user', 'category']),
        ]
    
    def __str__(self) -> str:
        return f"{self.get_type_display()} - R$ {self.amount} ({self.date})"
    
    def clean(self):
        """
        Validação customizada para garantir que:
        - O tipo da transação corresponde ao tipo da categoria
        - O usuário da transação é o mesmo da categoria
        """
        from django.core.exceptions import ValidationError
        
        if self.category and self.type != self.category.type:
            raise ValidationError({
                'category': f'A categoria deve ser do tipo "{self.get_type_display()}"'
            })
        
        if self.category and self.user != self.category.user:
            raise ValidationError({
                'category': 'A categoria deve pertencer ao mesmo usuário'
            })
    
    def save(self, *args, **kwargs):
        """Override save para executar validação."""
        self.full_clean()
        super().save(*args, **kwargs)

