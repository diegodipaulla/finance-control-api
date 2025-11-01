# 🧪 Guia de Testes com Insomnia - Finance Control API

## 📥 Importar Collection

1. Abra o Insomnia
2. Clique em **Create** → **Import**
3. Selecione o arquivo `insomnia_collection.json`
4. A collection "Finance Control API" será importada com 4 pastas organizadas

---

## 🎯 Roteiro de Testes Completo

### ✅ PASSO 1: Iniciar o Servidor

```bash
cd finance-control-api
source .venv/bin/activate  # ou .venv/bin/activate.fish
python3 manage.py runserver
```

Servidor rodando em: http://localhost:8000

---

### ✅ PASSO 2: Autenticação (Pasta 🔐)

#### 2.1 - Registrar Usuário
- Execute: **1. Registrar Usuário**
- ✅ Status esperado: **201 Created**
- 📋 Resposta:
  ```json
  {
    "user": { "username": "...", "email": "..." },
    "tokens": {
      "access": "eyJ0eXAiOiJKV1Q...",
      "refresh": "eyJ0eXAiOiJKV1Q..."
    }
  }
  ```

#### 2.2 - Copiar Token de Acesso
1. Copie o valor de `tokens.access`
2. Vá em **Manage Environments** (ícone de engrenagem no topo)
3. Cole o token em `access_token`
4. Copie também o `refresh` em `refresh_token`
5. Clique em **Done**

#### 2.3 - Fazer Login
- Execute: **2. Login (Obter JWT)**
- ✅ Status esperado: **200 OK**
- Use este endpoint sempre que o token expirar

#### 2.4 - Ver Perfil
- Execute: **4. Ver Perfil**
- ✅ Status esperado: **200 OK**
- Deve retornar seus dados

#### 2.5 - Atualizar Perfil
- Execute: **5. Atualizar Perfil**
- ✅ Status esperado: **200 OK**
- Modifique os campos conforme desejar

---

### ✅ PASSO 3: Criar Categorias (Pasta 📁)

#### 3.1 - Criar Categoria de Entrada (Salário)
- Execute: **2. Criar Categoria (Entrada)**
- ✅ Status esperado: **201 Created**
- 📋 Resposta:
  ```json
  {
    "id": 1,
    "name": "Salário",
    "type": "entrada",
    "description": "Salário mensal",
    "transactions_count": 0
  }
  ```
- **⚠️ IMPORTANTE**: Copie o `id` retornado
- Cole em **Manage Environments** → `category_entrada_id`

#### 3.2 - Criar Categoria de Saída (Alimentação)
- Execute: **3. Criar Categoria (Saída)**
- ✅ Status esperado: **201 Created**
- **⚠️ IMPORTANTE**: Copie o `id` retornado
- Cole em **Manage Environments** → `category_saida_id`

#### 3.3 - Criar Mais Categorias
Execute **4. Criar Mais Categorias** múltiplas vezes, alterando:
```json
// Exemplos:
{ "name": "Transporte", "type": "saida", "description": "Uber, gasolina" }
{ "name": "Freelance", "type": "entrada", "description": "Trabalhos extras" }
{ "name": "Lazer", "type": "saida", "description": "Cinema, shows" }
{ "name": "Saúde", "type": "saida", "description": "Farmácia, médicos" }
```

#### 3.4 - Listar Categorias
- Execute: **1. Listar Categorias**
- ✅ Status esperado: **200 OK**
- Deve listar todas as categorias criadas

#### 3.5 - Filtrar Categorias
- Execute: **5. Filtrar Categorias (Entrada)**
- Execute: **6. Filtrar Categorias (Saída)**
- Veja a diferença nos resultados

#### 3.6 - Buscar Categoria
- Execute: **7. Buscar Categoria**
- Teste com diferentes termos: "salário", "transporte", etc.

---

### ✅ PASSO 4: Criar Transações (Pasta 💰)

#### 4.1 - Criar Transação de Entrada
- Execute: **2. Criar Transação (Entrada)**
- ✅ Status esperado: **201 Created**
- Certifique-se que `category_entrada_id` está configurado!

#### 4.2 - Criar Transação de Saída
- Execute: **3. Criar Transação (Saída)**
- ✅ Status esperado: **201 Created**
- Certifique-se que `category_saida_id` está configurado!

#### 4.3 - Popular com Várias Transações
Execute **4. Criar Várias Transações** múltiplas vezes com dados diferentes:

**Exemplos de Entradas:**
```json
{ "category": 1, "type": "entrada", "amount": "5000.00", "date": "2024-11-01", "description": "Salário de novembro" }
{ "category": 2, "type": "entrada", "amount": "1500.00", "date": "2024-11-10", "description": "Freelance projeto X" }
{ "category": 1, "type": "entrada", "amount": "800.00", "date": "2024-11-15", "description": "Bônus" }
```

**Exemplos de Saídas:**
```json
{ "category": 3, "type": "saida", "amount": "450.00", "date": "2024-11-03", "description": "Mercado mensal" }
{ "category": 4, "type": "saida", "amount": "280.00", "date": "2024-11-05", "description": "Uber do mês" }
{ "category": 5, "type": "saida", "amount": "150.00", "date": "2024-11-12", "description": "Cinema e jantar" }
{ "category": 3, "type": "saida", "amount": "120.00", "date": "2024-11-18", "description": "Restaurante" }
{ "category": 6, "type": "saida", "amount": "200.00", "date": "2024-11-20", "description": "Farmácia" }
```

#### 4.4 - Listar Transações
- Execute: **1. Listar Transações**
- ✅ Status esperado: **200 OK**
- Deve listar todas as transações criadas

#### 4.5 - Testar Filtros

**Filtrar por Tipo:**
- Execute: **5. Filtrar por Tipo**
- Mude na URL: `?type=entrada` ou `?type=saida`

**Filtrar por Categoria:**
- Execute: **6. Filtrar por Categoria**
- Usa o `category_saida_id` da variável de ambiente

**Filtrar por Data:**
- Execute: **7. Filtrar por Data**
- Teste diferentes períodos

**Filtrar por Mês:**
- Execute: **8. Filtrar por Mês**
- Formato: `?month=2024-11`

**Buscar:**
- Execute: **9. Buscar Transações**
- Teste com: "mercado", "uber", "salário", etc.

#### 4.6 - Ver Estatísticas
- Execute: **10. Estatísticas**
- ✅ Status esperado: **200 OK**
- 📋 Resposta:
  ```json
  {
    "total_entradas": "7300.00",
    "total_saidas": "1200.00",
    "saldo": "6100.00",
    "total_transacoes": 8
  }
  ```

#### 4.7 - Detalhar, Atualizar e Deletar
1. Copie um `id` de transação da listagem
2. Cole em **Manage Environments** → `transaction_id`
3. Execute: **11. Detalhar Transação**
4. Execute: **12. Atualizar Transação**
5. Execute: **13. Deletar Transação** (⚠️ cuidado!)

---

### ✅ PASSO 5: Relatórios (Pasta 📊)

#### 5.1 - Resumo Geral
- Execute: **1. Resumo Geral**
- ✅ Status esperado: **200 OK**
- 📋 Resposta completa com:
  ```json
  {
    "periodo": "Todos os períodos",
    "resumo_geral": {
      "total_entradas": "7300.00",
      "total_saidas": "1200.00",
      "saldo": "6100.00",
      "total_transacoes": 8,
      "quantidade_entradas": 3,
      "quantidade_saidas": 5
    },
    "por_categoria": {
      "entradas": [
        {
          "categoria_id": 1,
          "categoria_nome": "Salário",
          "total": "5800.00",
          "quantidade": 2
        }
      ],
      "saidas": [
        {
          "categoria_id": 3,
          "categoria_nome": "Alimentação",
          "total": "570.00",
          "quantidade": 2
        }
      ]
    }
  }
  ```

#### 5.2 - Resumo por Período
- Execute: **2. Resumo por Período**
- Ajuste as datas na URL conforme necessário

#### 5.3 - Resumo Mensal
- Execute: **3. Resumo Mensal**
- Teste com diferentes meses: `?month=2024-10`, `?month=2024-11`

---

## 🧪 Testes Adicionais

### Teste de Validações

#### ❌ Testar Erro: Senha Não Coincide
```json
// Em: 1. Registrar Usuário
{
  "username": "teste2",
  "email": "teste2@example.com",
  "password": "Senha123!",
  "password_confirm": "SenhaDiferente123!",
  "first_name": "Test",
  "last_name": "User"
}
```
✅ Deve retornar: **400 Bad Request** com erro de validação

#### ❌ Testar Erro: Email Duplicado
- Tente registrar novamente com o mesmo email
- ✅ Deve retornar: **400 Bad Request**

#### ❌ Testar Erro: Tipo Incompatível
```json
// Em: 3. Criar Transação (Saída)
{
  "category": 1,  // Categoria de ENTRADA
  "type": "saida",  // Tipo SAÍDA (incompatível!)
  "amount": "100.00",
  "date": "2024-11-01"
}
```
✅ Deve retornar: **400 Bad Request**

#### ❌ Testar Erro: Valor Negativo
```json
{
  "category": 1,
  "type": "entrada",
  "amount": "-100.00",  // Negativo!
  "date": "2024-11-01"
}
```
✅ Deve retornar: **400 Bad Request**

#### ❌ Testar Erro: Sem Autenticação
- Remova o header `Authorization` de qualquer request
- ✅ Deve retornar: **401 Unauthorized**

---

## 📊 Cenário Completo de Teste

Execute nesta ordem para um teste completo:

1. ✅ Registrar usuário
2. ✅ Copiar e configurar token
3. ✅ Criar 2 categorias de entrada (Salário, Freelance)
4. ✅ Criar 4 categorias de saída (Alimentação, Transporte, Lazer, Saúde)
5. ✅ Criar 3 transações de entrada (R$ 5000, R$ 1500, R$ 800)
6. ✅ Criar 10 transações de saída (variar valores e categorias)
7. ✅ Listar todas as categorias
8. ✅ Listar todas as transações
9. ✅ Filtrar transações por tipo (entrada/saída)
10. ✅ Filtrar transações por mês
11. ✅ Ver estatísticas gerais
12. ✅ Ver relatório completo
13. ✅ Ver relatório mensal
14. ✅ Atualizar uma transação
15. ✅ Atualizar perfil do usuário
16. ✅ Fazer logout

---

## 💡 Dicas Importantes

### 🔑 Token Expirado?
- Se receber **401 Unauthorized**, seu token expirou
- Execute: **2. Login (Obter JWT)** novamente
- Copie o novo `access_token`

### 📝 Variáveis de Ambiente
Mantenha sempre atualizadas:
- `access_token` - Token JWT (expira em 60 min)
- `refresh_token` - Token de renovação
- `category_entrada_id` - ID de uma categoria de entrada
- `category_saida_id` - ID de uma categoria de saída
- `transaction_id` - ID de uma transação para testes

### 🔍 Dicas de Uso
- Use **Ctrl+E** (ou Cmd+E no Mac) para abrir variáveis de ambiente rapidamente
- Duplique requisições para testar com dados diferentes
- Use a aba **Timeline** para ver headers e detalhes da resposta
- A aba **Preview** mostra o JSON formatado

### 🎨 Organizando
- As pastas já estão organizadas por funcionalidade
- Requisições estão numeradas na ordem de execução
- Use tags e cores para marcar requisições importantes

---

## 🚀 Próximos Passos

Após testar toda a API:

1. Acesse a **documentação Swagger**: http://localhost:8000/api/docs/
2. Teste o **Admin Django**: http://localhost:8000/admin/
3. Execute os **testes automatizados**: `pytest -v`
4. Confira o **coverage**: `pytest --cov`

---

## 📞 Problemas?

### Erro 404 Not Found
- Verifique se o servidor está rodando
- Confirme a URL base: `http://localhost:8000/api/v1`

### Erro 500 Internal Server Error
- Veja o log do servidor no terminal
- Pode ser problema de validação ou configuração

### Variável não encontrada
- Certifique-se de ter copiado os IDs para as variáveis de ambiente
- Use o formato correto: `{{ _.nome_variavel }}`

---

✨ **Pronto para testar!** Boa sorte e divirta-se explorando a Finance Control API! 🎉
