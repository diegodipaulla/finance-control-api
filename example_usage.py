"""
Exemplo de uso da Finance Control API usando Python requests.
"""
import requests
from decimal import Decimal
from datetime import date

# Configuração
BASE_URL = "http://localhost:8000/api/v1"

# 1. Registrar usuário
print("🔐 Registrando usuário...")
register_data = {
    "username": "exemplo",
    "email": "exemplo@email.com",
    "password": "SenhaForte123!",
    "password_confirm": "SenhaForte123!",
    "first_name": "Usuario",
    "last_name": "Exemplo"
}

response = requests.post(f"{BASE_URL}/auth/register/", json=register_data)
if response.status_code == 201:
    tokens = response.json()['tokens']
    access_token = tokens['access']
    print("✅ Usuário registrado com sucesso!")
    print(f"Token de acesso: {access_token[:50]}...")
else:
    print(f"❌ Erro ao registrar: {response.json()}")
    exit(1)

# Headers com autenticação
headers = {"Authorization": f"Bearer {access_token}"}

# 2. Criar categorias
print("\n📁 Criando categorias...")
categorias = [
    {"name": "Salário", "type": "entrada", "description": "Renda mensal"},
    {"name": "Freelance", "type": "entrada", "description": "Trabalhos extras"},
    {"name": "Alimentação", "type": "saida", "description": "Mercado e restaurantes"},
    {"name": "Transporte", "type": "saida", "description": "Uber, gasolina, etc"}
]

categoria_ids = {}
for cat_data in categorias:
    response = requests.post(f"{BASE_URL}/categories/", json=cat_data, headers=headers)
    if response.status_code == 201:
        cat = response.json()
        categoria_ids[cat['name']] = cat['id']
        print(f"✅ Categoria '{cat['name']}' criada")
    else:
        print(f"❌ Erro ao criar categoria: {response.json()}")

# 3. Criar transações
print("\n💰 Criando transações...")
transacoes = [
    {
        "category": categoria_ids["Salário"],
        "type": "entrada",
        "amount": "5000.00",
        "date": str(date.today()),
        "description": "Salário de novembro"
    },
    {
        "category": categoria_ids["Freelance"],
        "type": "entrada",
        "amount": "1500.00",
        "date": str(date.today()),
        "description": "Projeto freelance"
    },
    {
        "category": categoria_ids["Alimentação"],
        "type": "saida",
        "amount": "450.00",
        "date": str(date.today()),
        "description": "Compras no mercado"
    },
    {
        "category": categoria_ids["Transporte"],
        "type": "saida",
        "amount": "280.00",
        "date": str(date.today()),
        "description": "Uber e gasolina"
    }
]

for trans_data in transacoes:
    response = requests.post(f"{BASE_URL}/transactions/", json=trans_data, headers=headers)
    if response.status_code == 201:
        trans = response.json()
        print(f"✅ Transação de R$ {trans['amount']} criada")
    else:
        print(f"❌ Erro ao criar transação: {response.json()}")

# 4. Listar transações
print("\n📋 Listando transações...")
response = requests.get(f"{BASE_URL}/transactions/", headers=headers)
if response.status_code == 200:
    transacoes_list = response.json()['results']
    print(f"Total de transações: {len(transacoes_list)}")
    for trans in transacoes_list:
        print(f"  - {trans['date']}: {trans['category_name']} - R$ {trans['amount']} ({trans['type']})")

# 5. Obter estatísticas
print("\n📊 Obtendo estatísticas...")
response = requests.get(f"{BASE_URL}/transactions/stats/", headers=headers)
if response.status_code == 200:
    stats = response.json()
    print(f"Total de entradas: R$ {stats['total_entradas']}")
    print(f"Total de saídas: R$ {stats['total_saidas']}")
    print(f"Saldo: R$ {stats['saldo']}")

# 6. Obter relatório resumido
print("\n📈 Obtendo relatório...")
response = requests.get(f"{BASE_URL}/reports/summary/", headers=headers)
if response.status_code == 200:
    report = response.json()
    print(f"Período: {report['periodo']}")
    print(f"Saldo final: R$ {report['resumo_geral']['saldo']}")
    
    print("\nEntradas por categoria:")
    for cat in report['por_categoria']['entradas']:
        print(f"  - {cat['categoria_nome']}: R$ {cat['total']} ({cat['quantidade']} transações)")
    
    print("\nSaídas por categoria:")
    for cat in report['por_categoria']['saidas']:
        print(f"  - {cat['categoria_nome']}: R$ {cat['total']} ({cat['quantidade']} transações)")

print("\n✨ Exemplo concluído com sucesso!")
