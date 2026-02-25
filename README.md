# 🍕 Zomato Backend — Production FastAPI App

A production-grade food delivery backend built with FastAPI, PostgreSQL, Redis, and Elasticsearch.

## Stack
| Layer | Technology |
|---|---|
| API | FastAPI + Uvicorn |
| Reverse Proxy | NGINX |
| Database | PostgreSQL 15 (async via asyncpg) |
| Cache + Queue | Redis 7 |
| Search | Elasticsearch 8 |
| Payments | Razorpay / Stripe |
| Auth | JWT + Bcrypt |
| Containers | Docker + Docker Compose |

## Quick Start

```bash
# 1. Clone and enter
git clone https://github.com/YOUR_USERNAME/zomato-backend.git
cd zomato-backend

# 2. Set up environment
cp .env.example .env
# Edit .env with your values

# 3. Boot everything
docker compose up --build

# 4. Visit API docs
open http://localhost/docs
```

## API Domains
- `POST /api/v1/auth/register` — Register user
- `POST /api/v1/auth/login` — Login, get JWT
- `GET  /api/v1/restaurants` — List restaurants
- `GET  /api/v1/search?q=biryani` — Search via Elasticsearch
- `POST /api/v1/orders` — Place an order
- `WS   /api/v1/tracking/track/{order_id}` — Live order tracking
- `POST /api/v1/payments/create-order` — Initiate payment

## Project Structure
```
app/
├── main.py          # Entry point, routers, CORS
├── core/
│   ├── config.py    # All settings from .env
│   ├── database.py  # Async SQLAlchemy setup
│   ├── security.py  # JWT + password hashing
│   ├── cache.py     # Redis helpers
│   └── rate_limiter.py
├── api/             # One folder per domain
│   ├── auth/
│   ├── restaurants/
│   ├── orders/
│   ├── payments/
│   ├── reviews/
│   ├── search/
│   └── tracking/
├── models/          # SQLAlchemy DB models
├── schemas/         # Pydantic request/response schemas
└── services/        # Business logic
```
