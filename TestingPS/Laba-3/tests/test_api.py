import pytest

from backend.app import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def sign_in(client):
    assert client.post("/api/users/register", json={"fullName": "Renat", "email": "r@example.test", "password": "StudyPass123"}).status_code == 201
    response = client.post("/api/users/login", json={"email": "r@example.test", "password": "StudyPass123"})
    assert response.status_code == 200
    return {"Authorization": "Bearer " + response.json["token"]}


def test_public_catalog(client):
    assert client.get("/api/health").json == {"status": "ok"}
    assert len(client.get("/api/products").json) == 3
    assert client.get("/api/products/1").json["price"] == 40
    assert client.get("/api/products/404").status_code == 404


def test_order_flow(client):
    headers = sign_in(client)
    assert client.get("/api/cart", headers=headers).json == []
    response = client.post("/api/cart/add", headers=headers, json={"productId": "1", "quantity": 2, "size": "M", "price": 1})
    assert response.status_code == 201
    assert response.json["cartItem"]["price"] == 40
    order = client.post("/api/orders/create", headers=headers, json={"shippingAddress": "Moscow 123", "totalPrice": 1})
    assert order.status_code == 201
    assert order.json["order"]["totalPrice"] == 80
    assert client.get("/api/cart", headers=headers).json == []
    assert len(client.get("/api/orders/get", headers=headers).json) == 1


def test_remove_flow(client):
    headers = sign_in(client)
    item = client.post("/api/cart/add", headers=headers, json={"productId": "1"}).json["cartItem"]
    assert client.delete("/api/cart/remove/" + item["_id"], headers=headers).status_code == 200
    assert client.delete("/api/cart/remove/" + item["_id"], headers=headers).status_code == 404


@pytest.mark.parametrize("path", ["/api/cart", "/api/orders/get"])
def test_protected_routes(client, path):
    assert client.get(path).status_code == 401
    assert client.get(path, headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_validation(client):
    assert client.post("/api/users/register", json={}).status_code == 400
    assert client.post("/api/users/login", json={}).status_code == 401
    headers = sign_in(client)
    assert client.post("/api/orders/create", headers=headers, json={"shippingAddress": "Moscow"}).status_code == 400
    assert client.post("/api/cart/add", headers=headers, json={"productId": "404"}).status_code == 404
    assert client.post("/api/cart/add", headers=headers, data="{", content_type="application/json").status_code == 400
