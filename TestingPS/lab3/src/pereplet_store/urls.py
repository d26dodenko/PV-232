from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.catalog, name="catalog"),
    path("register/", views.register, name="register"),
    path("login/", LoginView.as_view(template_name="store/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("cart/", views.cart, name="cart"),
    path("cart/add/<slug:sku>/", views.cart_add, name="cart-add"),
    path("cart/remove/<slug:sku>/", views.cart_remove, name="cart-remove"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/<int:pk>/", views.receipt, name="receipt"),
]
