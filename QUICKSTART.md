# 🚀 Quick Start Guide - Finance Control API

## Começando em 5 minutos

### 1️⃣ Configuração Inicial

```bash
# Clone o repositório
git clone <seu-repo-url>
cd finance-control-api

# Crie o ambiente virtual
python3 -m venv .venv

# Ative o ambiente virtual
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows

# Instale as dependências
pip install -r requirements.txt

# Configure o .env
cp .env.example .env
# Edite .env se necessário

# Execute as migrações
python3 manage.py migrate

# (Opcional) Crie um superusuário
python3 manage.py createsuperuser
```

### 2️⃣ Inicie o Servidor

```bash
python3 manage.py runserver
```

Acesse: http://localhost:8000/api/docs/

### 3️⃣ Teste a API

#### Registrar usuário:
```bash
curl -X POST http://localhost:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "teste",
    "email": "teste@example.com",
    "password": "SenhaForte123!",
    "password_confirm": "SenhaForte123!"
  }'
```

#### Fazer login:
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "teste",
    "password": "SenhaForte123!"
  }'
```

Salve o `access` token da resposta!

#### Criar categoria:
```bash
curl -X POST http://localhost:8000/api/v1/categories/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -d '{
    "name": "Salário",
    "type": "entrada"
  }'
```

#### Criar transação:
```bash
curl -X POST http://localhost:8000/api/v1/transactions/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -d '{
    "category": 1,
    "type": "entrada",
    "amount": "5000.00",
    "date": "2024-11-01",
    "description": "Salário mensal"
  }'
```

#### Ver relatório:
```bash
curl -X GET "http://localhost:8000/api/v1/reports/summary/" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

### 4️⃣ Explorar a API

Abra no navegador:
- **Swagger UI**: http://localhost:8000/api/docs/
- **Admin Django**: http://localhost:8000/admin/

### 5️⃣ Executar Testes

```bash
pytest -v
```

---

## 📱 Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/v1/auth/register/` | Registrar usuário |
| POST | `/api/v1/auth/login/` | Login (obtém JWT) |
| GET | `/api/v1/auth/profile/` | Ver perfil |
| GET/POST | `/api/v1/categories/` | Listar/criar categorias |
| GET/POST | `/api/v1/transactions/` | Listar/criar transações |
| GET | `/api/v1/transactions/stats/` | Estatísticas |
| GET | `/api/v1/reports/summary/` | Relatório completo |

## 🔗 Links Úteis

- [Documentação Completa](README.md)
- [Exemplo de Uso Python](example_usage.py)
- [Django Docs](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)

## 💡 Dicas

1. Use o Swagger UI para testar todos os endpoints interativamente
2. Todos os endpoints (exceto registro/login) requerem autenticação
3. O token JWT expira em 60 minutos (configurável no .env)
4. Use filtros para refinar as consultas (ex: `?type=saida&month=2024-11`)

## 🐛 Problemas Comuns

**Erro de migração?**
```bash
python3 manage.py migrate --run-syncdb
```

**Token expirado?**
Use o endpoint `/api/v1/auth/refresh/` com seu refresh token

**Erro de permissão?**
Certifique-se de incluir o header `Authorization: Bearer <token>`

---

✨ **Pronto para usar!** Qualquer dúvida, consulte o [README.md](README.md) completo.
