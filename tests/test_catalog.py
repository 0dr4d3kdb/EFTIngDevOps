from fastapi.testclient import TestClient
from catalog.main import app

client = TestClient(app)

def test_listar_productos():
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.json()) == 3

def test_producto_existente():
    response = client.get("/products/p1")
    assert response.status_code == 200
    assert response.json()["price"] == 24990

def test_producto_inexistente():
    response = client.get("/products/no-existe")
    assert response.status_code == 404

def test_stock_producto_existente():
    response = client.get("/products/p1/stock")
    assert response.status_code == 200
    assert response.json()["stock"] == 10

def test_stock_producto_inexistente():
    response = client.get("/products/no-existe/stock")
    assert response.status_code == 404

def test_stock_bajo_por_defecto():
    response = client.get("/stock/bajo")
    assert response.status_code == 200
    assert {item["id"] for item in response.json()} == {"p2", "p3"}

def test_stock_bajo_con_umbral():
    response = client.get("/stock/bajo?umbral=2")
    assert response.status_code == 200
    assert response.json() == [{"id": "p3", "stock": 2}]