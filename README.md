# 💰 Finance Control API

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![Django](https://img.shields.io/badge/django-5.0-green.svg)
![DRF](https://img.shields.io/badge/DRF-3.14+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![GitHub](https://img.shields.io/github/license/diegodipaulla/finance-control-api)
![GitHub stars](https://img.shields.io/github/stars/diegodipaulla/finance-control-api)

**Finance Control API** é uma API REST profissional para controle financeiro pessoal, desenvolvida com Django 5 e Django REST Framework. Permite gerenciar transações, categorias e gerar relatórios financeiros detalhados.

## 🚀 Funcionalidades

- ✅ **Autenticação JWT** - Registro, login e gerenciamento de perfil
- ✅ **Categorias** - Crie e organize categorias de entrada e saída
- ✅ **Transações** - Registre suas despesas e receitas
- ✅ **Relatórios** - Visualize resumos financeiros com totais e saldos
- ✅ **Filtros Avançados** - Filtre por data, categoria, tipo e mais
- ✅ **Documentação Swagger** - API totalmente documentada
- ✅ **Testes Completos** - Suite de testes com pytest
- ✅ **Segurança** - Isolamento de dados por usuário

## 📋 Pré-requisitos

- Python 3.12+
- pip
- virtualenv (opcional, mas recomendado)

## 🛠️ Instalação e Configuração

### 1. Clone o repositório

```bash
git clone https://github.com/diegodipaulla/finance-control-api.git
cd finance-control-api
```

### 2. Crie e ative o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate  # No macOS/Linux
# ou
.venv\Scripts\activate  # No Windows
```

**Para Fish shell (macOS):**
```fish
source .venv/bin/activate.fish
```

### 3. Instale as dependências

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e ajuste conforme necessário:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:
```env
SECRET_KEY=sua-chave-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Execute as migrações

```bash
python3 manage.py migrate
```

### 6. Crie um superusuário (opcional)

```bash
python3 manage.py createsuperuser
```

### 7. Inicie o servidor

```bash
python3 manage.py runserver
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação da API

Após iniciar o servidor, acesse:

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **Schema OpenAPI**: http://localhost:8000/api/schema/

## 🔐 Autenticação

A API utiliza JWT (JSON Web Tokens) para autenticação.

### Registro de Usuário

```bash
POST /api/v1/auth/register/
Content-Type: application/json

{
  "username": "usuario",
  "email": "usuario@example.com",
  "password": "SenhaForte123!",
  "password_confirm": "SenhaForte123!",
  "first_name": "Nome",
  "last_name": "Sobrenome"
}
```

### Login

```bash
POST /api/v1/auth/login/
Content-Type: application/json

{
  "username": "usuario",
  "password": "SenhaForte123!"
}
```

Resposta:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Usando o Token

Inclua o token de acesso no header das requisições:

```bash
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

## 📖 Endpoints Principais

### Categorias

```bash
# Listar categorias
GET /api/v1/categories/

# Criar categoria
POST /api/v1/categories/
{
  "name": "Salário",
  "type": "entrada",
  "description": "Renda mensal"
}

# Filtrar por tipo
GET /api/v1/categories/?type=entrada
```

### Transações

```bash
# Listar transações
GET /api/v1/transactions/

# Criar transação
POST /api/v1/transactions/
{
  "category": 1,
  "type": "saida",
  "amount": "150.00",
  "date": "2024-11-01",
  "description": "Compras no mercado"
}

# Filtros disponíveis
GET /api/v1/transactions/?type=saida
GET /api/v1/transactions/?category=1
GET /api/v1/transactions/?date_from=2024-11-01
GET /api/v1/transactions/?date_to=2024-11-30
GET /api/v1/transactions/?month=2024-11

# Estatísticas
GET /api/v1/transactions/stats/
```

### Relatórios

```bash
# Resumo financeiro geral
GET /api/v1/reports/summary/

# Resumo por período
GET /api/v1/reports/summary/?date_from=2024-11-01&date_to=2024-11-30

# Resumo mensal
GET /api/v1/reports/summary/?month=2024-11
```

Resposta do relatório:
```json
{
  "periodo": "11/2024",
  "resumo_geral": {
    "total_entradas": "5000.00",
    "total_saidas": "1500.00",
    "saldo": "3500.00",
    "total_transacoes": 15,
    "quantidade_entradas": 3,
    "quantidade_saidas": 12
  },
  "por_categoria": {
    "entradas": [
      {
        "categoria_id": 1,
        "categoria_nome": "Salário",
        "total": "5000.00",
        "quantidade": 3
      }
    ],
    "saidas": [
      {
        "categoria_id": 2,
        "categoria_nome": "Alimentação",
        "total": "800.00",
        "quantidade": 8
      }
    ]
  }
}
```

## 🧪 Testes

Execute os testes com pytest:

```bash
# Todos os testes
pytest

# Com cobertura
pytest --cov=. --cov-report=html

# Testes específicos
pytest users/tests/
pytest core/tests/

# Modo verbose
pytest -v
```

Visualize o relatório de cobertura:
```bash
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

## 📁 Estrutura do Projeto

```
finance-control-api/
├── finance_control/         # Configurações do projeto
│   ├── settings.py         # Configurações Django
│   ├── urls.py             # URLs principais
│   └── wsgi.py             # WSGI config
│
├── users/                   # App de usuários
│   ├── models.py           # Modelo User customizado
│   ├── serializers.py      # Serializers de autenticação
│   ├── views.py            # Views de registro/login
│   ├── urls.py             # URLs do app
│   └── tests/              # Testes do app
│
├── core/                    # App principal
│   ├── models.py           # Models Category e Transaction
│   ├── serializers.py      # Serializers
│   ├── views.py            # ViewSets
│   ├── urls.py             # URLs e routers
│   ├── admin.py            # Configuração admin
│   ├── services/           # Lógica de negócio
│   │   └── reports.py      # Serviço de relatórios
│   └── tests/              # Testes do app
│
├── requirements.txt         # Dependências Python
├── pytest.ini              # Configuração pytest
├── .coveragerc             # Configuração coverage
├── .env.example            # Exemplo de variáveis de ambiente
├── .gitignore              # Arquivos ignorados pelo git
└── README.md               # Este arquivo
```

## 🗄️ Models

### User (Customizado)
- Estende `AbstractUser` do Django
- Campos: username, email, first_name, last_name
- Suporta futuras customizações

### Category
- `user`: ForeignKey para User
- `name`: Nome da categoria (max 100 caracteres)
- `type`: Tipo ("entrada" ou "saida")
- `description`: Descrição opcional
- **Constraint**: Unicidade por (user, name, type)

### Transaction
- `user`: ForeignKey para User
- `category`: ForeignKey para Category (PROTECT)
- `type`: Tipo ("entrada" ou "saida")
- `amount`: Decimal (12 dígitos, 2 decimais, min 0.01)
- `date`: Data da transação
- `description`: Descrição opcional
- **Validação**: Tipo deve corresponder ao tipo da categoria

## 🔒 Segurança

- ✅ Autenticação JWT com tokens de acesso e refresh
- ✅ Todas as rotas protegidas (exceto registro e login)
- ✅ Isolamento de dados por usuário
- ✅ Validação de permissões em todas as operações
- ✅ Proteção contra CSRF
- ✅ CORS configurável
- ✅ Validação de senhas fortes
- ✅ Emails únicos

## 🚀 Deploy

### Preparação para Produção

1. **Configure variáveis de ambiente de produção**:
```env
DEBUG=False
SECRET_KEY=sua-chave-secreta-forte
ALLOWED_HOSTS=seu-dominio.com
DATABASE_URL=postgresql://user:pass@host:port/db
```

2. **Use PostgreSQL** (recomendado):
```python
# No settings.py, já configurado para usar DATABASE_URL
```

3. **Colete arquivos estáticos**:
```bash
python3 manage.py collectstatic --noinput
```

### Deploy no Render

1. Crie um novo Web Service no [Render](https://render.com)
2. Conecte seu repositório
3. Configure:
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate`
   - **Start Command**: `gunicorn finance_control.wsgi:application`
4. Adicione variáveis de ambiente
5. Deploy!

### Deploy no Railway

1. Instale o CLI do Railway: `npm i -g @railway/cli`
2. Execute:
```bash
railway login
railway init
railway up
```

## 🛠️ Tecnologias Utilizadas

- **Django 5.0** - Framework web
- **Django REST Framework 3.14+** - API REST
- **Simple JWT** - Autenticação JWT
- **drf-spectacular** - Documentação OpenAPI/Swagger
- **pytest** - Framework de testes
- **PostgreSQL** - Banco de dados (produção)
- **SQLite** - Banco de dados (desenvolvimento)
- **Gunicorn** - Servidor WSGI
- **WhiteNoise** - Servir arquivos estáticos

## 📝 Convenções de Código

- ✅ PEP 8 - Style Guide for Python Code
- ✅ Docstrings em todas as classes e funções
- ✅ Type hints onde aplicável
- ✅ Nomes descritivos em português
- ✅ Commits semânticos (feat, fix, docs, test, etc.)

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'feat: adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

Desenvolvido com ❤️ por [Diego Di Paulla](https://github.com/diegodipaulla)

## 📞 Contato

- GitHub: [@diegodipaulla](https://github.com/diegodipaulla)
- LinkedIn: [Diego Di Paulla](https://linkedin.com/in/diegodipaulla)
- Email: diegodipaulla@outlook.com

---

⭐ Se este projeto te ajudou, considere dar uma estrela no repositório!
