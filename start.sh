#!/bin/bash
# Script de inicialização do projeto Finance Control API

echo "🚀 Iniciando Finance Control API..."
echo ""

# Verificar se o ambiente virtual existe
if [ ! -d ".venv" ]; then
    echo "❌ Ambiente virtual não encontrado!"
    echo "Execute: python3 -m venv .venv"
    exit 1
fi

# Ativar ambiente virtual
echo "✅ Ativando ambiente virtual..."
source .venv/bin/activate

# Verificar se as dependências estão instaladas
echo "✅ Verificando dependências..."
pip install -q -r requirements.txt

# Executar migrações
echo "✅ Executando migrações..."
python3 manage.py migrate

# Verificar configuração
echo "✅ Verificando configuração..."
python3 manage.py check

echo ""
echo "✨ Tudo pronto!"
echo ""
echo "📝 Para criar um superusuário: python3 manage.py createsuperuser"
echo "🚀 Para iniciar o servidor: python3 manage.py runserver"
echo "🧪 Para executar os testes: pytest"
echo "📚 Documentação: http://localhost:8000/api/docs/"
echo ""
