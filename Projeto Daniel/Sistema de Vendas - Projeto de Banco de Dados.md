# Sistema de Vendas - Projeto de Banco de Dados

Este projeto implementa um sistema completo de gerenciamento de vendas com CRUD para Clientes, Produtos e Pedidos, integração com MongoDB para dados consolidados e dashboard web interativo.

## Funcionalidades

### CRUD Completo
- **Clientes**: Criar, listar, obter, atualizar e deletar clientes
- **Produtos**: Criar, listar, obter, atualizar e deletar produtos  
- **Vendas/Pedidos**: Criar, listar, obter, atualizar e deletar vendas

### Integração MongoDB
- Consolidação automática de dados do SQL para MongoDB
- Dashboard com métricas em tempo real:
  - Total de clientes
  - Total de produtos
  - Total de vendas e valor total
  - Produto mais vendido

### Dashboard Web
- Interface web responsiva para visualização dos dados
- Atualização automática dos dados
- Botões para consolidar dados e atualizar dashboard

## Tecnologias Utilizadas

- **Backend**: Flask + SQLAlchemy
- **Banco SQL**: SQLite (desenvolvimento)
- **Banco NoSQL**: MongoDB
- **Frontend**: HTML, CSS, JavaScript
- **Python**: 3.11

## Estrutura do Projeto

```
posweb2025/
├── app/
│   ├── config.py          # Configurações dos bancos de dados
│   ├── main.py            # Aplicação Flask principal
│   ├── models.py          # Modelos SQLAlchemy
│   ├── sql_service.py     # Serviços para operações SQL
│   ├── nosql_service.py   # Serviços para MongoDB
│   └── consolidacao.py    # Lógica de consolidação de dados
├── templates/
│   └── dashboard.html     # Interface web do dashboard
├── run.py                 # Script principal de execução
├── init_db.py            # Script para inicializar o banco
├── test_api.py           # Testes automatizados da API
└── requirements.txt      # Dependências do projeto
```

## Instalação e Execução

### 1. Clonar o repositório
```bash
git clone https://github.com/danielbrandao/posweb2025
cd posweb2025
```

### 2. Criar ambiente virtual
```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements_utf8.txt
pip install pymongo flask-cors requests
```

### 4. Configurar MongoDB
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

### 5. Inicializar banco de dados
```bash
python init_db.py
```

### 6. Executar aplicação
```bash
python run.py
```

A aplicação estará disponível em:
- API: http://localhost:5000
- Dashboard Web: http://localhost:5000/dashboard-web

## Endpoints da API

### Clientes
- `GET /clientes` - Listar todos os clientes
- `POST /clientes` - Criar novo cliente
- `GET /clientes/{id}` - Obter cliente específico
- `PUT /clientes/{id}` - Atualizar cliente
- `DELETE /clientes/{id}` - Deletar cliente

### Produtos
- `GET /produtos` - Listar todos os produtos
- `POST /produtos` - Criar novo produto
- `GET /produtos/{id}` - Obter produto específico
- `PUT /produtos/{id}` - Atualizar produto
- `DELETE /produtos/{id}` - Deletar produto

### Vendas
- `GET /vendas` - Listar todas as vendas
- `POST /vendas` - Criar nova venda
- `GET /vendas/{id}` - Obter venda específica
- `PUT /vendas/{id}` - Atualizar venda
- `DELETE /vendas/{id}` - Deletar venda

### Dashboard
- `GET /dashboard` - Obter todos os dados consolidados
- `POST /dashboard/consolidar` - Consolidar dados do SQL para MongoDB
- `GET /dashboard/total_clientes` - Total de clientes
- `GET /dashboard/total_produtos` - Total de produtos
- `GET /dashboard/vendas` - Dados de vendas
- `GET /dashboard/produto_mais_vendido` - Produto mais vendido

## Testes

Execute os testes automatizados:
```bash
python test_api.py
```

## Exemplos de Uso

### Criar Cliente
```bash
curl -X POST http://localhost:5000/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "email": "joao@email.com",
    "cpf": "12345678901",
    "data_nascimento": "1990-05-15"
  }'
```

### Criar Produto
```bash
curl -X POST http://localhost:5000/produtos \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Notebook Dell",
    "preco": 2500.00,
    "descricao": "Notebook para trabalho",
    "categoria": "Eletrônicos"
  }'
```

### Criar Venda
```bash
curl -X POST http://localhost:5000/vendas \
  -H "Content-Type: application/json" \
  -d '{
    "id_cliente": 1,
    "id_produto": 1,
    "valor_total": 2500.00
  }'
```

### Consolidar Dados
```bash
curl -X POST http://localhost:5000/dashboard/consolidar
```

## Recursos Adicionais

- **CORS habilitado** para integração frontend-backend
- **Consolidação automática** de dados no MongoDB
- **Dashboard responsivo** com atualização em tempo real
- **Testes automatizados** para validação da API
- **Documentação completa** da API

## Autor

Projeto desenvolvido para a disciplina de Banco de Dados - Pós-Web 2025

