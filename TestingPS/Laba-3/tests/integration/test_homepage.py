import os

import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")


@pytest.mark.external
def test_public_store_homepage_is_available():
    response = requests.get(BASE_URL, timeout=30)
    assert response.status_code == 200
    assert "text/html" in response.headers.get("Content-Type", "")
    assert "Automation Exercise" in response.text
