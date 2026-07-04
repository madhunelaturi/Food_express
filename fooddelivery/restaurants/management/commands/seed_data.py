from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from restaurants.models import Restaurant, MenuItem

User = get_user_model()

RESTAURANTS = [
    {
        'name': 'Spice Route',
        'cuisine': 'Indian',
        'description': 'Authentic North & South Indian curries, biryanis and tandoori specialties.',
        'image_url': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600',
        'rating': 4.6, 'delivery_time': '25-35 min', 'delivery_fee': 1.99,
        'address': '12 Curry Lane, Hyderabad',
        'menu': [
            ('Butter Chicken', 'Creamy tomato curry with tandoori chicken', 12.99, 'Main', False),
            ('Paneer Tikka Masala', 'Grilled cottage cheese in spiced gravy', 11.49, 'Main', True),
            ('Chicken Biryani', 'Fragrant basmati rice with spiced chicken', 13.99, 'Rice', False),
            ('Veg Biryani', 'Basmati rice with mixed vegetables & spices', 10.99, 'Rice', True),
            ('Garlic Naan', 'Tandoor baked flatbread with garlic butter', 3.49, 'Bread', True),
            ('Samosa (2 pcs)', 'Crispy pastry filled with spiced potatoes', 4.49, 'Starter', True),
            ('Gulab Jamun', 'Sweet milk dumplings in sugar syrup', 4.99, 'Dessert', True),
        ],
    },
    {
        'name': 'Bella Napoli',
        'cuisine': 'Italian',
        'description': 'Wood-fired pizzas, fresh pasta and classic Italian trattoria fare.',
        'image_url': 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600',
        'rating': 4.7, 'delivery_time': '30-40 min', 'delivery_fee': 2.49,
        'address': '45 Trattoria St, Hyderabad',
        'menu': [
            ('Margherita Pizza', 'San Marzano tomato, mozzarella, basil', 11.99, 'Pizza', True),
            ('Pepperoni Pizza', 'Classic pepperoni with mozzarella', 13.49, 'Pizza', False),
            ('Spaghetti Carbonara', 'Egg, pancetta, pecorino, black pepper', 12.49, 'Pasta', False),
            ('Fettuccine Alfredo', 'Creamy parmesan sauce', 11.49, 'Pasta', True),
            ('Caprese Salad', 'Tomato, mozzarella, basil, olive oil', 8.49, 'Salad', True),
            ('Garlic Bread', 'Toasted baguette with garlic herb butter', 4.99, 'Starter', True),
            ('Tiramisu', 'Espresso-soaked ladyfingers, mascarpone', 6.49, 'Dessert', True),
        ],
    },
    {
        'name': 'Dragon Wok',
        'cuisine': 'Chinese',
        'description': 'Wok-fired favorites - noodles, fried rice, dim sum and more.',
        'image_url': 'https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600',
        'rating': 4.4, 'delivery_time': '20-30 min', 'delivery_fee': 1.49,
        'address': '8 Wok Ave, Hyderabad',
        'menu': [
            ('Kung Pao Chicken', 'Spicy stir-fry with peanuts & chilies', 11.99, 'Main', False),
            ('Veg Fried Rice', 'Wok-tossed rice with mixed vegetables', 8.99, 'Rice', True),
            ('Chicken Fried Rice', 'Wok-tossed rice with chicken & egg', 9.99, 'Rice', False),
            ('Hakka Noodles', 'Stir-fried noodles with vegetables', 9.49, 'Noodles', True),
            ('Spring Rolls (4pcs)', 'Crispy vegetable rolls', 5.49, 'Starter', True),
            ('Manchurian', 'Fried vegetable balls in tangy sauce', 8.49, 'Starter', True),
            ('Sesame Chicken', 'Crispy chicken glazed with sesame sauce', 12.49, 'Main', False),
        ],
    },
    {
        'name': 'Burger Barn',
        'cuisine': 'American',
        'description': 'Juicy burgers, crispy fries and thick shakes.',
        'image_url': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600',
        'rating': 4.3, 'delivery_time': '20-30 min', 'delivery_fee': 1.99,
        'address': '101 Grill Rd, Hyderabad',
        'menu': [
            ('Classic Cheeseburger', 'Beef patty, cheddar, lettuce, tomato', 8.99, 'Burger', False),
            ('Veggie Burger', 'Plant-based patty with all the fixings', 8.49, 'Burger', True),
            ('Bacon BBQ Burger', 'Beef patty, bacon, BBQ sauce, onion rings', 10.49, 'Burger', False),
            ('French Fries', 'Crispy golden fries', 3.99, 'Sides', True),
            ('Onion Rings', 'Battered crispy onion rings', 4.49, 'Sides', True),
            ('Chocolate Milkshake', 'Rich and creamy chocolate shake', 4.99, 'Drinks', True),
            ('Chicken Tenders (5pcs)', 'Breaded crispy chicken tenders', 7.99, 'Sides', False),
        ],
    },
    {
        'name': 'Sushi Sora',
        'cuisine': 'Japanese',
        'description': 'Fresh sushi, sashimi and Japanese comfort food.',
        'image_url': 'https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600',
        'rating': 4.8, 'delivery_time': '35-45 min', 'delivery_fee': 3.49,
        'address': '77 Sakura St, Hyderabad',
        'menu': [
            ('California Roll', 'Crab, avocado, cucumber', 7.99, 'Sushi', False),
            ('Spicy Tuna Roll', 'Tuna, spicy mayo, cucumber', 8.99, 'Sushi', False),
            ('Vegetable Roll', 'Avocado, cucumber, carrot, pickled radish', 6.99, 'Sushi', True),
            ('Salmon Sashimi (6pcs)', 'Fresh sliced salmon', 11.99, 'Sashimi', False),
            ('Chicken Katsu', 'Breaded chicken cutlet with tonkatsu sauce', 12.99, 'Main', False),
            ('Miso Soup', 'Traditional soybean paste soup', 3.49, 'Soup', True),
            ('Gyoza (6pcs)', 'Pan-fried pork dumplings', 6.49, 'Starter', False),
        ],
    },
    {
        'name': 'Taco Fiesta',
        'cuisine': 'Mexican',
        'description': 'Street-style tacos, burritos and fresh guacamole.',
        'image_url': 'https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=600',
        'rating': 4.5, 'delivery_time': '20-30 min', 'delivery_fee': 1.99,
        'address': '23 Fiesta Blvd, Hyderabad',
        'menu': [
            ('Chicken Tacos (3pcs)', 'Grilled chicken, salsa, cilantro, onion', 8.49, 'Tacos', False),
            ('Veggie Burrito', 'Beans, rice, cheese, guacamole', 8.99, 'Burrito', True),
            ('Beef Burrito', 'Seasoned beef, rice, beans, cheese', 9.99, 'Burrito', False),
            ('Nachos Supreme', 'Loaded with cheese, jalapenos, guac, sour cream', 9.49, 'Starter', True),
            ('Guacamole & Chips', 'Fresh made guacamole with tortilla chips', 5.99, 'Starter', True),
            ('Churros', 'Cinnamon sugar dusted churros', 4.99, 'Dessert', True),
        ],
    },
]


class Command(BaseCommand):
    help = 'Seeds the database with sample restaurants, menu items, and demo accounts.'

    def handle(self, *args, **options):
        if Restaurant.objects.exists():
            self.stdout.write(self.style.WARNING('Restaurants already exist — skipping seed.'))
        else:
            for data in RESTAURANTS:
                menu = data.pop('menu')
                restaurant = Restaurant.objects.create(**data)
                for name, description, price, category, is_veg in menu:
                    MenuItem.objects.create(
                        restaurant=restaurant, name=name, description=description,
                        price=price, category=category, is_veg=is_veg,
                    )
            self.stdout.write(self.style.SUCCESS(f'Seeded {len(RESTAURANTS)} restaurants with menus.'))

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@fooddelivery.com', 'admin12345')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin12345'))

        if not User.objects.filter(username='demo').exists():
            demo = User.objects.create_user('demo', 'demo@fooddelivery.com', 'demo12345')
            demo.address = '221B Baker Street'
            demo.first_name = 'Demo'
            demo.last_name = 'User'
            demo.save()
            self.stdout.write(self.style.SUCCESS('Created demo user: demo / demo12345'))
