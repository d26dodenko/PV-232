from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from .catalog import BOOKS, search_books
from .models import CartLine, Order
from .orders import add_to_cart, cart_positions, place_order


@require_GET
def catalog(request):
    query = request.GET.get("q", "")
    return render(request, "store/catalog.html", {"books": search_books(query), "query": query})


@require_http_methods(["GET", "POST"])
def register(request):
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Аккаунт создан. Войдите, чтобы заказать книги.")
        return redirect("login")
    return render(request, "store/register.html", {"form": form})


@login_required
@require_GET
def cart(request):
    positions = cart_positions(request.user)
    total = sum(p.subtotal for p in positions)
    return render(request, "store/cart.html", {"positions": positions, "total": total})


@login_required
@require_POST
def cart_add(request, sku):
    if sku not in BOOKS:
        raise Http404
    try:
        add_to_cart(request.user, BOOKS[sku], request.POST.get("quantity", "1"))
    except ValueError as error:
        messages.error(request, str(error))
    return redirect("cart")


@login_required
@require_POST
def cart_remove(request, sku):
    CartLine.objects.filter(user=request.user, sku=sku).delete()
    return redirect("cart")


@login_required
@require_POST
def checkout(request):
    try:
        order = place_order(request.user)
    except ValueError as error:
        messages.error(request, str(error))
        return redirect("cart")
    return redirect("receipt", pk=order.pk)


@login_required
@require_GET
def receipt(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, "store/receipt.html", {"order": order})
