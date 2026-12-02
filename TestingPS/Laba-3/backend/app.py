"""API для реального HTTP-взаимодействия с адаптированным frontend."""
from flask import Flask, jsonify, request

from backend.domain import PRODUCTS, Shop


def create_app(shop=None):
    app = Flask(__name__)
    store = shop if shop is not None else Shop()

    @app.errorhandler(ValueError)
    def invalid(error):
        return jsonify(message=str(error)), 400

    @app.errorhandler(PermissionError)
    def unauthorized(error):
        return jsonify(message=str(error)), 401

    @app.errorhandler(LookupError)
    def missing(error):
        return jsonify(message=str(error)), 404

    def user_id():
        token = request.headers.get("Authorization", "").removeprefix("Bearer ")
        return store.authorize(token)

    @app.get("/api/health")
    def health():
        return jsonify(status="ok")

    @app.post("/api/users/register")
    def register():
        body = request.get_json()
        uid = store.register(body.get("fullName"), body.get("email"), body.get("password"))
        return jsonify(message="Signup successful", userId=uid), 201

    @app.post("/api/users/login")
    def login():
        body = request.get_json()
        token, uid = store.login(body.get("email"), body.get("password"))
        return jsonify(message="Login successful", token=token, userId=uid)

    @app.get("/api/products")
    def products():
        return jsonify(PRODUCTS)

    @app.get("/api/products/<pid>")
    def product(pid):
        item = next((p for p in PRODUCTS if p["_id"] == pid), None)
        if item is None:
            raise LookupError("Product not found")
        return jsonify(item)

    @app.get("/api/cart")
    def cart():
        return jsonify(store.carts[user_id()])

    @app.post("/api/cart/add")
    def add():
        uid = user_id()
        body = request.get_json()
        item = store.add(uid, body.get("productId"), body.get("quantity", 1), body.get("size", "S"))
        return jsonify(message="Added to cart successfully", cartItem=item), 201

    @app.delete("/api/cart/remove/<item_id>")
    def remove(item_id):
        store.remove(user_id(), item_id)
        return jsonify(message="Product removed from cart")

    @app.post("/api/orders/create")
    def checkout():
        uid = user_id()
        order = store.checkout(uid, request.get_json().get("shippingAddress"))
        return jsonify(message="Order added successfully", order=order), 201

    @app.get("/api/orders/get")
    def orders():
        return jsonify(store.orders[user_id()])

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5050, debug=False)
