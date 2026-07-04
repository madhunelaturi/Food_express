from itertools import groupby

from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from .models import Restaurant, MenuItem
from orders.cart import Cart


def home(request):
    query = request.GET.get('q', '').strip()
    cuisine = request.GET.get('cuisine', '').strip()

    restaurants = Restaurant.objects.filter(is_active=True)
    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query) | Q(cuisine__icontains=query)
        )
    if cuisine:
        restaurants = restaurants.filter(cuisine=cuisine)

    all_cuisines = (
        Restaurant.objects.filter(is_active=True)
        .values_list('cuisine', flat=True)
        .distinct()
        .order_by('cuisine')
    )

    return render(request, 'restaurants/home.html', {
        'restaurants': restaurants,
        'cuisines': all_cuisines,
        'selected_cuisine': cuisine,
        'query': query,
    })


def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk, is_active=True)
    items = restaurant.menu_items.filter(available=True).order_by('category', 'name')

    grouped = []
    for category, group in groupby(items, key=lambda item: item.category):
        grouped.append((category, list(group)))

    cart = Cart(request)

    return render(request, 'restaurants/restaurant_detail.html', {
        'restaurant': restaurant,
        'grouped_items': grouped,
        'cart': cart,
    })
