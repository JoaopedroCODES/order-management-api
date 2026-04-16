# 🛒 Order Management API
 
A robust REST API for order management, built with **FastAPI** and designed with security and scalability in mind. Features JWT authentication, role-based access control (RBAC), and a clean layered architecture.
 
---
 
## ✨ Features
 
- 🔐 **Authentication** — JWT-based login with OAuth2 refresh token flow and Swagger UI integration
- 👥 **RBAC** — Role-based access control (admin vs. order owner)
- 📦 **Order Management** — Create, list, filter, retrieve, and cancel orders
- 🔍 **Advanced Querying** — Pagination, filtering by status and date range
- 🗃️ **Database Migrations** — Managed with Alembic
- 🧪 **Automated Tests** — Contract and integration tests with pytest
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| ORM | [SQLAlchemy](https://www.sqlalchemy.org/) |
| Migrations | [Alembic](https://alembic.sqlalchemy.org/) |
| Auth | JWT + OAuth2 |
| Testing | [pytest](https://pytest.org/) |
| Validation | [Pydantic](https://docs.pydantic.dev/) |
 
---
 
## 🚀 Getting Started
 
### Prerequisites
 
- Python 3.11+
- pip or [uv](https://github.com/astral-sh/uv)
### Installation
 
```bash
# Clone the repository
git clone https://github.com/JoaopedroCODES/order-management-api.git
cd order-management-api
 
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
 
# Install dependencies
pip install -r requirements.txt
```
 
### Environment Variables
 
Create a `.env` file in the root directory:
 
```env
DATABASE_URL=sqlite:///./orders.db   # or your PostgreSQL URL
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```
 
### Database Setup
 
```bash
# Run migrations
alembic upgrade head
```
 
### Running the API
 
```bash
uvicorn app.main:app --reload
```
 
The API will be available at `http://localhost:8000`.  
Interactive docs at `http://localhost:8000/docs`.
 
---
 
## 📡 API Endpoints
 
### Auth
 
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/register` | Create a new user account |
| `POST` | `/auth/login` | Login and receive JWT tokens |
| `POST` | `/auth/refresh` | Refresh access token |
 
### Orders
 
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| `POST` | `/orders` | Create a new order | ✅ |
| `GET` | `/orders` | List orders with pagination and filters | ✅ |
| `GET` | `/orders/{id}` | Get a specific order | ✅ |
| `POST` | `/orders/{id}/cancel` | Cancel an order | ✅ Admin or owner |
 
### Query Parameters — `GET /orders`
 
| Parameter | Type | Description |
|---|---|---|
| `status` | string | Filter by order status |
| `start_date` | date | Filter from date |
| `end_date` | date | Filter to date |
| `page` | int | Page number (default: 1) |
| `size` | int | Items per page (default: 20) |
 
---
 
## 🔐 Authentication Flow
 
1. Register via `POST /auth/register`
2. Login via `POST /auth/login` — receive `access_token` and `refresh_token`
3. Use `Authorization: Bearer <access_token>` header on protected routes
4. When the access token expires, call `POST /auth/refresh` with the refresh token
> In Swagger UI (`/docs`), click **Authorize** and paste your token to test protected routes directly.
 
---
 
## 🧪 Running Tests
 
```bash
# Run all tests
pytest
 
# Run only contract tests
pytest tests/contract
 
# Run only integration tests
pytest tests/integration
 
# With coverage report
pytest --cov=app
```
 
---
 
## 📁 Project Structure
 
```
order-management-api/
├── app/
│   ├── api/              # Route handlers
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   └── main.py           # App entry point
├── alembic/              # Database migrations
├── specs/                # Spec-driven development artifacts
├── tests/
│   ├── contract/         # Contract tests
│   └── integration/      # Integration tests
├── .env.example
├── requirements.txt
└── README.md
```
 
---
 
## 📄 License
 
This project is open source and available under the [MIT License](LICENSE).
 
---
 
<p align="center">Built with ❤️ using FastAPI</p>