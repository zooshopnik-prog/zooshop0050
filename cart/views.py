from django.shortcuts import redirect, render, get_object_or_404
from shop.models import Product
from .cart import Cart

def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    override_quantity = request.method == 'POST' and 'quantity' in request.POST

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        quantity = 1

    if override_quantity and quantity < 1:
        cart.remove(product)
        return redirect('cart:cart_detail')

    quantity = max(quantity, 1)
    cart.add(product=product, quantity=quantity, override_quantity=override_quantity)
    return redirect('cart:cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


