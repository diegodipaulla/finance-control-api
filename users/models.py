"""
Modelos de usuário para o sistema Finance Control.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Modelo de usuário customizado.
    
    Estende o AbstractUser do Django para permitir futuras customizações
    como campos adicionais (telefone, foto de perfil, etc).
    """
    email = models.EmailField(
        'Email',
        unique=True,
        help_text='Email único do usuário para login'
    )
    
    # Campos adicionais opcionais
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"{self.username} ({self.email})"

