from dataclasses import dataclass

from django.db import transaction

from .catalog import BOOKS, Book, add_copies
from .models import CartLine, Order, OrderLine


@dataclass(frozen=True)
class Position:
    book: Book
    quantity: int

    @property
    def subtotal(self):
        return self.book.price * self.quantity


@transaction.atomic
def add_to_cart(user, book, raw_quantity):
    line = CartLine.objects.filter(user=user, sku=book.sku).first()
    quantity = add_copies(line.quantity if line else 0, raw_quantity)
    CartLine.objects.update_or_create(user=user, sku=book.sku, defaults={"quantity": quantity})


def cart_positions(user):
    return [
        Position(BOOKS[line.sku], line.quantity)
        for line in CartLine.objects.filter(user=user).order_by("pk")
    ]


@transaction.atomic
def place_order(user):
    positions = cart_positions(user)
    if not positions:
        raise ValueError("В корзине нет книг для заказа.")
    order = Order.objects.create(user=user, total=sum(p.subtotal for p in positions))
    OrderLine.objects.bulk_create(
        [
            OrderLine(order=order, title=p.book.title, unit_price=p.book.price, quantity=p.quantity)
            for p in positions
        ]
    )
    CartLine.objects.filter(user=user).delete()
    return order
