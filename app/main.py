from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.database import init_db
from app.api.auth.router import router as auth_router
from app.api.restaurants.router import router as restaurant_router
from app.api.orders.router import router as order_router
from app.api.payments.router import router as payment_router
from app.api.reviews.router import router as review_router
from app.api.search.router import router as search_router
from app.api.tracking.router import router as tracking_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    await init_db()
    print("✅ Database initialized")
    yield
    print("👋 Shutting down...")


app = FastAPI(
    title="Zomato API",
    description="Production-grade food delivery backend",
    version="1.0.0",
    lifespan=lifespan,
)

# ── CORS ─────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # Next.js dev
        "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────────────
app.include_router(auth_router,       prefix="/api/v1/auth",        tags=["Auth"])
app.include_router(restaurant_router, prefix="/api/v1/restaurants",  tags=["Restaurants"])
app.include_router(order_router,      prefix="/api/v1/orders",       tags=["Orders"])
app.include_router(payment_router,    prefix="/api/v1/payments",     tags=["Payments"])
app.include_router(review_router,     prefix="/api/v1/reviews",      tags=["Reviews"])
app.include_router(search_router,     prefix="/api/v1/search",       tags=["Search"])
app.include_router(tracking_router,   prefix="/api/v1/tracking",     tags=["Tracking"])


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "version": "1.0.0"}
