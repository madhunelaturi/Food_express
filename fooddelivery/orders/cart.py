from decimal import Decimal

from restaurants.models import MenuItem

CART_SESSION_KEY = 'cart'


class Cart:
    """A simple session-backed shopping cart.

    Structure stored in the session:
        {
            "restaurant_id": 3,
            "items": {
                "12": {"quantity": 2},
                "15": {"quantity": 1},
            }
        }

    The cart is restricted to a single restaurant at a time — adding an
    item from a different restaurant will prompt the user to clear the cart.
    """

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if not cart:
            cart = {'restaurant_id': None, 'items': {}}
            self.session[CART_SESSION_KEY] = cart
        self.cart = cart

    def save(self):
        self.session[CART_SESSION_KEY] = self.cart
        self.session.modified = True

    def add(self, menu_item, quantity=1):
        item_id = str(menu_item.id)

        # Switching restaurants clears the existing cart.
        if self.cart['restaurant_id'] and self.cart['restaurant_id'] != menu_item.restaurant_id:
            self.clear()

        self.cart['restaurant_id'] = menu_item.restaurant_id

        if item_id in self.cart['items']:
            self.cart['items'][item_id]['quantity'] += quantity
        else:
            self.cart['items'][item_id] = {'quantity': quantity}

        self.save()

    def update(self, menu_item_id, quantity):
        item_id = str(menu_item_id)
        if item_id in self.cart['items']:
            if quantity <= 0:
                del self.cart['items'][item_id]
            else:
                self.cart['items'][item_id]['quantity'] = quantity
            if not self.cart['items']:
                self.cart['restaurant_id'] = None
            self.save()

    def remove(self, menu_item_id):
        self.update(menu_item_id, 0)

    def clear(self):
        self.cart = {'restaurant_id': None, 'items': {}}
        self.save()

    def __len__(self):
        return sum(entry['quantity'] for entry in self.cart['items'].values())

    def __iter__(self):
        ids = self.cart['items'].keys()
        menu_items = MenuItem.objects.filter(id__in=ids)
        items_map = {str(item.id): item for item in menu_items}

        for item_id, entry in self.cart['items'].items():
            menu_item = items_map.get(item_id)
            if not menu_item:
                continue
            quantity = entry['quantity']
            yield {
                'menu_item': menu_item,
                'quantity': quantity,
                'line_total': menu_item.price * quantity,
            }

    @property
    def restaurant(self):
        if not self.cart['restaurant_id']:
            return None
        from restaurants.models import Restaurant
        return Restaurant.objects.filter(id=self.cart['restaurant_id']).first()

    @property
    def subtotal(self):
        return sum((entry['line_total'] for entry in self), Decimal('0.00'))

    @property
    def delivery_fee(self):
        restaurant = self.restaurant
        return restaurant.delivery_fee if restaurant else Decimal('0.00')

    @property
    def total(self):
        return self.subtotal + self.delivery_fee

    @property
    def is_empty(self):
        return len(self.cart['items']) == 0
