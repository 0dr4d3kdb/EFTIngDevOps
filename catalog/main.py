from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="catalog")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

PRODUCTS = {
    "p1": {"name": "Teclado", "price": 24990},
    "p2": {"name": "Mouse", "price": 12990},
    "p3": {"name": "Monitor", "price": 189990},
}

STOCK = {
    "p1": 10,
    "p2": 5,
    "p3": 2,
}


@app.get("/products")
def list_products():
    return [{"id": pid, **product} for pid, product in PRODUCTS.items()]


@app.get("/products/{product_id}")
def get_product(product_id: str):
    product = PRODUCTS.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"id": product_id, **product}

@app.get("/products/{product_id}/stock")
def get_stock(product_id: str):
    if product_id not in PRODUCTS:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"id": product_id, "stock": STOCK.get(product_id, 0)}

@app.get("/stock/bajo")
def low_stock(umbral: int = 5):
    """Reporte de productos cuyo stock es menor o igual al umbral indicado."""
    return [
        {"id": pid, "stock": qty}
        for pid, qty in STOCK.items()
        if qty <= umbral
    ]

@app.get("/health")
def health():
    return {"status": "ok"}