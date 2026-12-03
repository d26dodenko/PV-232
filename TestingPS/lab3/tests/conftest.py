import pytest


@pytest.fixture
def reader(django_user_model, db):
    return django_user_model.objects.create_user(username="reader", password="Shelf-reader-27")


@pytest.fixture
def signed_in(client, reader):
    client.force_login(reader)
    return client
