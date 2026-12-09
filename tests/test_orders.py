from unittest.mock import patch, Mock
from fastapi.testclient import TestClient
from orders.main import app

client = TestClient(app)

def test_crear_orden():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": "p1",
        "name": "Teclado",
        "price": 24990
    }

    with patch(
        "orders.main.httpx.get",
        return_value=mock_response
    ):
        response = client.post(
            "/orders?product_id=p1&quantity=2"
        )

    assert response.status_code == 200
    assert response.json()["total"] == 49980

def test_cantidad_invalida():
    response = client.post(
        "/orders?product_id=p1&quantity=-1"
    )
    assert response.status_code == 422

def test_product_id_invalido():
    response = client.post(
        "/orders?product_id=..%2Fadmin&quantity=1"
    )
    assert response.status_code == 400

def test_catalogo_payload_invalido():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"id": "p1"}

    with patch(
        "orders.main.httpx.get",
        return_value=mock_response
    ):
        response = client.post(
            "/orders?product_id=p1&quantity=2"
        )

    assert response.status_code == 502

def _post_con_payload(payload):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = payload

    with patch("orders.main.httpx.get", return_value=mock_response):
        return client.post("/orders?product_id=p1&quantity=2")

def test_catalogo_precio_no_numerico():
    response = _post_con_payload({"id": "p1", "name": "Teclado", "price": "abc"})
    assert response.status_code == 502

def test_catalogo_precio_negativo():
    response = _post_con_payload({"id": "p1", "name": "Teclado", "price": -1})
    assert response.status_code == 502

def test_catalogo_nombre_vacio():
    response = _post_con_payload({"id": "p1", "name": "   ", "price": 1000})
    assert response.status_code == 502