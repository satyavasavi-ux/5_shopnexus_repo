from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="ShopNexus API", version="1.0.0", description="Distributed E-Commerce Marketplace")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
@app.get("/health")
def health():
    return {"status": "ok", "service": "shopnexus", "version": "1.0.0"}
@app.get("/")
def root():
    return {"message": "ShopNexus API", "docs": "/docs", "health": "/health"}

# Routers will be included via modules
try:
    from app.modules.auth.routes import router as auth_router
    app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
except Exception: pass
try:
    from app.modules.catalog.routes import router as catalog_router
    app.include_router(catalog_router, prefix="/api/v1/catalog", tags=["catalog"])
except Exception: pass
try:
    from app.modules.inventory.routes import router as inventory_router
    app.include_router(inventory_router, prefix="/api/v1/inventory", tags=["inventory"])
except Exception: pass
try:
    from app.modules.cart.routes import router as cart_router
    app.include_router(cart_router, prefix="/api/v1/cart", tags=["cart"])
except Exception: pass
try:
    from app.modules.orders.routes import router as orders_router
    app.include_router(orders_router, prefix="/api/v1/orders", tags=["orders"])
except Exception: pass
try:
    from app.modules.payments.routes import router as payments_router
    app.include_router(payments_router, prefix="/api/v1/payments", tags=["payments"])
except Exception: pass
try:
    from app.modules.sellers.routes import router as sellers_router
    app.include_router(sellers_router, prefix="/api/v1/sellers", tags=["sellers"])
except Exception: pass
try:
    from app.modules.reviews.routes import router as reviews_router
    app.include_router(reviews_router, prefix="/api/v1/reviews", tags=["reviews"])
except Exception: pass
try:
    from app.modules.analytics.routes import router as analytics_router
    app.include_router(analytics_router, prefix="/api/v1/analytics", tags=["analytics"])
except Exception: pass

try:
    from app.modules.recommendations.routes import router as recommendations_router
    app.include_router(recommendations_router, prefix="/api/v1/recommendations", tags=["recommendations"])
except Exception: pass
