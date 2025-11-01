"""
Serializers para os modelos do app core (Category e Transaction).
"""
from rest_framework import serializers
from .models import Category, Transaction


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo Category.
    """
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    transactions_count = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Category
        fields = ('id', 'user', 'name', 'type', 'description', 'transactions_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_transactions_count(self, obj: Category) -> int:
        """Retorna a quantidade de transações associadas à categoria."""
        return obj.transactions.count()
    
    def validate_name(self, value: str) -> str:
        """Valida se o nome da categoria é único para o usuário e tipo."""
        user = self.context['request'].user
        type_value = self.initial_data.get('type')
        
        # Ao atualizar, ignora a própria categoria
        category_id = self.instance.id if self.instance else None
        
        exists = Category.objects.filter(
            user=user,
            name__iexact=value,
            type=type_value
        ).exclude(id=category_id).exists()
        
        if exists:
            raise serializers.ValidationError(
                f"Você já possui uma categoria '{value}' do tipo '{type_value}'."
            )
        
        return value.strip().title()


class TransactionSerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo Transaction.
    """
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_type = serializers.CharField(source='category.type', read_only=True)
    
    class Meta:
        model = Transaction
        fields = (
            'id', 'user', 'category', 'category_name', 'category_type',
            'type', 'amount', 'description', 'date',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def validate_category(self, value: Category) -> Category:
        """Valida se a categoria pertence ao usuário."""
        user = self.context['request'].user
        
        if value.user != user:
            raise serializers.ValidationError(
                "Você não pode usar uma categoria de outro usuário."
            )
        
        return value
    
    def validate(self, attrs: dict) -> dict:
        """Valida se o tipo da transação corresponde ao tipo da categoria."""
        category = attrs.get('category')
        transaction_type = attrs.get('type')
        
        if category and transaction_type and category.type != transaction_type:
            raise serializers.ValidationError({
                'type': f"O tipo da transação deve ser '{category.type}' para corresponder à categoria selecionada."
            })
        
        return attrs


class TransactionListSerializer(TransactionSerializer):
    """
    Serializer otimizado para listagem de transações.
    """
    class Meta(TransactionSerializer.Meta):
        fields = (
            'id', 'category', 'category_name', 'category_type',
            'type', 'amount', 'date', 'description'
        )
