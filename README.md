# order-management-api

Backend API inicial para gerenciamento de usuários, autenticação e pedidos com FastAPI.

## Estrutura atual

- `main.py`: cria a aplicação FastAPI e registra as rotas.
- `auth_routes.py`: rotas de autenticação.
- `order_routes.py`: rotas de pedidos.
- `models.py`: modelos SQLAlchemy e criação inicial do banco SQLite.
- `requirements.txt`: dependências do projeto.

## Como executar

1. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Inicie a API:
   ```bash
   uvicorn main:app --reload
   ```

## Rotas disponíveis

- `GET /` - health check da API.
- `GET /auth/` - rota inicial de autenticação.
- `GET /orders/` - rota inicial de pedidos.
