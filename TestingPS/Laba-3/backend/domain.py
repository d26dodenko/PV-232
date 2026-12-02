"""Бизнес-правила магазина; суммы хранятся в целых денежных единицах."""
from werkzeug.security import check_password_hash, generate_password_hash
from secrets import token_urlsafe

PRODUCTS = [
    {"_id": "1", "title": "Classic Shirt", "price": 40, "brand": "StudyShop"},
    {"_id": "2", "title": "Blue Jeans", "price": 60, "brand": "StudyShop"},
    {"_id": "3", "title": "Winter Jacket", "price": 120, "brand": "StudyShop"},
]
for product in PRODUCTS:
    product.update(images=["/product.svg"], img1="/product.svg", sizes=["S", "M", "L"],
                   rating=4.5, reviews="10", description="Local demonstration product",
                   originalPrice=product["price"] + 10, discount=10)


class Shop:
    """Память процесса вместо внешней БД: тесты создают отдельный экземпляр."""

    def __init__(self):
        self.users = {}
        self.tokens = {}
        self.carts = {}
        self.orders = {}

    def register(self, name, email, password):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name is required")
        if not isinstance(email, str) or "@" not in email:
            raise ValueError("Invalid email")
        if not isinstance(password, str) or len(password) < 8:
            raise ValueError("Password must contain at least 8 characters")
        email = email.strip().lower()
        if email in self.users:
            raise ValueError("Email already exists")
        uid = token_urlsafe(12)
        self.users[email] = {"id": uid, "password_hash": generate_password_hash(password)}
        self.carts[uid] = []
        self.orders[uid] = []
        return uid

    def login(self, email, password):
        user = self.users.get(str(email).strip().lower())
        if not user or not isinstance(password, str) or not check_password_hash(user["password_hash"], password):
            raise PermissionError("Invalid credentials")
        token = token_urlsafe(32)
        self.tokens[token] = user["id"]
        return token, user["id"]

    def authorize(self, token):
        if token not in self.tokens:
            raise PermissionError("Authentication required")
        return self.tokens[token]

    def add(self, uid, product_id, quantity, size):
        product = next((p for p in PRODUCTS if p["_id"] == product_id), None)
        if product is None:
            raise LookupError("Product not found")
        if type(quantity) is not int or quantity < 1 or quantity > 99:
            raise ValueError("Quantity must be an integer from 1 to 99")
        if size not in product["sizes"]:
            raise ValueError("Invalid size")
        item = dict(product, _id=token_urlsafe(10), productId=product_id, quantity=quantity, size=size)
        self.carts[uid].append(item)
        return item

    def remove(self, uid, item_id):
        item = next((i for i in self.carts[uid] if i["_id"] == item_id), None)
        if item is None:
            raise LookupError("Cart item not found")
        self.carts[uid].remove(item)

    def checkout(self, uid, address):
        if not isinstance(address, str) or len(address.strip()) < 5:
            raise ValueError("Shipping address is required")
        items = self.carts[uid]
        if not items:
            raise ValueError("Cart is empty")
        order = {"_id": token_urlsafe(12), "products": list(items),
                 "totalPrice": sum(i["price"] * i["quantity"] for i in items),
                 "shippingAddress": address.strip(), "paymentStatus": "Pending", "orderStatus": "Pending"}
        self.orders[uid].append(order)
        self.carts[uid] = []
        return order
