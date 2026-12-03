from unittest.mock import patch

import pytest
from django.test import Client
from django.urls import reverse

from pereplet_store.models import CartLine, Order, OrderLine
from pereplet_store.orders import place_order

pytestmark = pytest.mark.django_db


def test_registration_stores_a_usable_password(client, django_user_model):
    response = client.post(
        reverse("register"),
        {
            "username": "irina",
            "password1": "On-the-shelf-21",
            "password2": "On-the-shelf-21",
        },
    )
    assert response.url == reverse("login")
    assert django_user_model.objects.get(username="irina").check_password("On-the-shelf-21")


def test_existing_name_is_rejected(client, reader, django_user_model):
    response = client.post(
        reverse("register"),
        {
            "username": reader.username,
            "password1": "Other-shelf-43",
            "password2": "Other-shelf-43",
        },
    )
    assert "username" in response.context["form"].errors
    assert django_user_model.objects.count() == 1


def test_incorrect_password_keeps_session_anonymous(client, reader):
    response = client.post(reverse("login"), {"username": reader.username, "password": "incorrect"})
    assert response.context["form"].non_field_errors()
    assert "_auth_user_id" not in client.session


def test_search_is_available_to_guest(client):
    response = client.get("/", {"q": "дождя"})
    assert [b.sku for b in response.context["books"]] == ["rain-city"]
    assert "Город после дождя" in response.content.decode()


def test_guest_goes_to_login_before_cart(client):
    response = client.get(reverse("cart"))
    assert response.url == "/login/?next=/cart/"


def test_two_additions_merge_into_one_line(signed_in, reader):
    for quantity in ("2", "1"):
        response = signed_in.post(reverse("cart-add", args=["quiet-water"]), {"quantity": quantity})
        assert response.url == reverse("cart")
    line = CartLine.objects.get(user=reader)
    assert (line.sku, line.quantity) == ("quiet-water", 3)


def test_unknown_edition_creates_no_cart_line(signed_in):
    assert signed_in.post(reverse("cart-add", args=["missing"])).status_code == 404
    assert not CartLine.objects.exists()


def test_limit_leaves_previous_quantity(signed_in, reader):
    line = CartLine.objects.create(user=reader, sku="atlas", quantity=8)
    response = signed_in.post(reverse("cart-add", args=["atlas"]), {"quantity": "2"}, follow=True)
    assert "до 9 экземпляров" in response.content.decode()
    line.refresh_from_db()
    assert line.quantity == 8


def test_cart_removal_is_scoped_to_reader(signed_in, reader, django_user_model):
    other = django_user_model.objects.create_user("another-reader")
    for user in (reader, other):
        CartLine.objects.create(user=user, sku="atlas", quantity=1)
    signed_in.post(reverse("cart-remove", args=["atlas"]))
    assert list(CartLine.objects.values_list("user_id", flat=True)) == [other.pk]


def test_checkout_copies_prices_clears_only_own_cart(signed_in, reader, django_user_model):
    other = django_user_model.objects.create_user("another-reader")
    CartLine.objects.create(user=other, sku="atlas", quantity=1)
    CartLine.objects.create(user=reader, sku="quiet-water", quantity=2)
    CartLine.objects.create(user=reader, sku="september", quantity=1)
    response = signed_in.post(reverse("checkout"))
    order = Order.objects.get(user=reader)
    assert response.url == reverse("receipt", args=[order.pk])
    assert order.total == 1760
    assert list(order.lines.order_by("pk").values_list("title", "unit_price", "quantity")) == [
        ("Дом у тихой воды", 640, 2),
        ("Письма из сентября", 480, 1),
    ]
    assert list(CartLine.objects.values_list("user_id", flat=True)) == [other.pk]


def test_repeated_checkout_does_not_duplicate_order(signed_in, reader):
    CartLine.objects.create(user=reader, sku="atlas", quantity=1)
    signed_in.post(reverse("checkout"))
    response = signed_in.post(reverse("checkout"), follow=True)
    assert "нет книг для заказа" in response.content.decode()
    assert Order.objects.filter(user=reader).count() == 1


def test_failed_order_keeps_the_cart_and_rolls_back_receipt(reader):
    CartLine.objects.create(user=reader, sku="atlas", quantity=2)
    with (
        patch.object(OrderLine.objects, "bulk_create", side_effect=RuntimeError("write failed")),
        pytest.raises(RuntimeError, match="write failed"),
    ):
        place_order(reader)
    assert not Order.objects.exists()
    assert CartLine.objects.get(user=reader).quantity == 2


def test_receipt_visible_only_to_owner(signed_in, django_user_model):
    other = django_user_model.objects.create_user("another-reader")
    order = Order.objects.create(user=other, total=640)
    assert signed_in.get(reverse("receipt", args=[order.pk])).status_code == 404


def test_checkout_requires_post(signed_in):
    assert signed_in.get(reverse("checkout")).status_code == 405
    assert not Order.objects.exists()


def test_form_without_csrf_token_cannot_submit(reader):
    browser = Client(enforce_csrf_checks=True)
    browser.force_login(reader)
    assert browser.post(reverse("cart-add", args=["atlas"])).status_code == 403
    assert not CartLine.objects.exists()


def test_logout_ends_access_to_cart(signed_in):
    signed_in.post(reverse("logout"))
    assert signed_in.get(reverse("cart")).url == "/login/?next=/cart/"
