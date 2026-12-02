"""Запускается только явно, не входит в основной набор тестов."""


def test_intentional_failure():
    assert 2 + 2 == 5, "Intentional test failure to verify build blocking"
