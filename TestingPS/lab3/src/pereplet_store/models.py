from django.conf import settings
from django.db import models

from .catalog import MAX_COPIES


class CartLine(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    sku = models.SlugField()
    quantity = models.PositiveSmallIntegerField()

    class Meta:
        constraints = (
            models.UniqueConstraint(fields=["user", "sku"], name="cart_user_book"),
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1, quantity__lte=MAX_COPIES),
                name="cart_quantity_range",
            ),
        )


class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total = models.PositiveIntegerField()


class OrderLine(models.Model):
    order = models.ForeignKey(Order, related_name="lines", on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    unit_price = models.PositiveIntegerField()
    quantity = models.PositiveSmallIntegerField()
