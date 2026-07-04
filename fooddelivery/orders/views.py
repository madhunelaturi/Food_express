from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from restaurants.models import MenuItem
from .cart import Cart
from .models import Order, OrderItem


@require_POST
def cart_add(request, item_id):
    cart = Cart(request)
    menu_item = get_object_or_404(MenuItem, id=item_id, available=True)

    if cart.cart['restaurant_id'] and cart.cart['restaurant_id'] != menu_item.restaurant_id:
        messages.warning(
            request,
            'Your cart has items from another restaurant. Starting a new cart for '
            f'{menu_item.restaurant.name}.'
        )
        cart.clear()

    quantity = int(request.POST.get('quantity', 1))
    cart.add(menu_item, quantity=quantity)
    messages.success(request, f'Added {menu_item.name} to your cart.')
    return redirect(request.META.get('HTTP_REFERER', 'restaurants:home'))


@require_POST
def cart_update(request, item_id):
    cart = Cart(request)
    quantity = int(request.POST.get('quantity', 1))
    cart.update(item_id, quantity)
    return redirect('orders:cart_detail')


@require_POST
def cart_remove(request, item_id):
    cart = Cart(request)
    cart.remove(item_id)
    messages.info(request, 'Item removed from cart.')
    return redirect('orders:cart_detail')


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'orders/cart.html', {'cart': cart})


@login_required
def checkout(request):
    cart = Cart(request)
    if cart.is_empty:
        messages.warning(request, 'Your cart is empty.')
        return redirect('restaurants:home')

    if request.method == 'POST':
        address = request.POST.get('delivery_address', '').strip() or request.user.address
        payment_method = request.POST.get('payment_method', 'card')

        if not address:
            messages.error(request, 'Please provide a delivery address.')
            return render(request, 'orders/checkout.html', {'cart': cart})

        order = Order.objects.create(
            user=request.user,
            restaurant=cart.restaurant,
            subtotal=cart.subtotal,
            delivery_fee=cart.delivery_fee,
            total=cart.total,
            delivery_address=address,
            payment_method=payment_method,
        )
        for entry in cart:
            OrderItem.objects.create(
                order=order,
                menu_item=entry['menu_item'],
                name=entry['menu_item'].name,
                price=entry['menu_item'].price,
                quantity=entry['quantity'],
            )

        cart.clear()
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('orders:order_detail', pk=order.id)

    return render(request, 'orders/checkout.html', {'cart': cart})


@login_required
def order_list(request):
    orders = request.user.orders.select_related('restaurant').order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def advance_order_status(request, pk):
    """Lets restaurant/admin staff move an order to the next status step.
    Restricted to staff users — handy for demoing the tracking flow."""
    if not request.user.is_staff:
        messages.error(request, 'Only staff can update order status.')
        return redirect('orders:order_detail', pk=pk)

    order = get_object_or_404(Order, pk=pk)
    nxt = order.next_status
    if nxt:
        order.status = nxt
        order.save(update_fields=['status', 'updated_at'])
        messages.success(request, f'Order #{order.id} marked as {order.get_status_display()}.')
    return redirect('orders:order_detail', pk=pk)
