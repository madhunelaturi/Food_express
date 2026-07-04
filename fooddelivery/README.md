# FoodExpress — Django Food Delivery App

A complete food delivery web application built with **Django** (backend + server-rendered
frontend) and a **SQLite** database (Django's default — swappable to PostgreSQL/MySQL with
one settings change).

## Features

- **Accounts**: custom user model (username, email, phone, address), registration, login,
  logout, profile editing — all via Django's auth system.
- **Restaurants**: browsable restaurant list with search + cuisine filter, restaurant detail
  page with menu grouped by category (veg/non-veg indicators).
- **Cart**: session-based shopping cart (add / update quantity / remove), restricted to one
  restaurant at a time.
- **Checkout & Orders**: place an order from the cart, view order history, and track an
  order's status through a visual progress tracker (Pending → Confirmed → Preparing →
  Out for delivery → Delivered).
- **Admin panel**: full Django admin at `/admin/` to manage restaurants, menu items, users,
  and orders (inline menu editing, order line items, filters, search).
- **Staff order control**: staff users can advance an order to its next status from the
  order detail page (handy for demoing the tracking flow without a separate delivery app).
- **Database**: real relational schema via Django ORM — `User`, `Restaurant`, `MenuItem`,
  `Order`, `OrderItem` — with migrations.

## Project Structure

```
fooddelivery/
├── manage.py
├── requirements.txt
├── food_delivery/        # project settings, urls, wsgi/asgi
├── accounts/              # custom user model, auth views/forms
├── restaurants/           # Restaurant & MenuItem models, views, admin, seed command
├── orders/                 # Cart logic, Order/OrderItem models, checkout, tracking
├── templates/              # Bootstrap 5 templates (base, restaurants, orders, accounts)
└── static/css/style.css    # custom styling
```

## Setup

**Requirements:** Python 3.10+

```bash
# 1. Create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations (creates db.sqlite3 with all tables)
python manage.py makemigrations
python manage.py migrate

# 4. Seed sample restaurants, menus, and demo accounts
python manage.py seed_data

# 5. Run the dev server
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser.

### Demo accounts (created by `seed_data`)

| Role  | Username | Password    |
|-------|----------|-------------|
| Admin | `admin`  | `admin12345`|
| User  | `demo`   | `demo12345` |

Admin panel: **http://127.0.0.1:8000/admin/**

## Switching to PostgreSQL / MySQL

Django ships with SQLite configured by default (zero setup, file-based). To use a
production-grade database instead, edit `food_delivery/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'fooddelivery',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Then install the driver (`pip install psycopg2-binary` for Postgres, or
`mysqlclient` for MySQL) and re-run `python manage.py migrate`.

## How the pieces fit together

- **Cart** (`orders/cart.py`) is stored in the Django session (no DB writes until checkout),
  keyed by restaurant so a user can't accidentally mix two restaurants' items.
- **Checkout** (`orders/views.checkout`) converts the session cart into a persisted `Order`
  + `OrderItem` rows, then clears the session cart.
- **Order tracking** uses a `STATUS_STEPS` list on the `Order` model to compute progress for
  the visual tracker in `templates/orders/order_detail.html`.
- **Seed data** (`restaurants/management/commands/seed_data.py`) is a standard Django
  management command — run any time with `python manage.py seed_data`.

## Extending it

- Add Django REST Framework if you want a JSON API for a mobile app or React/Vue frontend
  instead of (or alongside) the server-rendered templates.
- Add Stripe/Razorpay for real payments in the checkout view.
- Add Django Channels + WebSockets for live order-status push updates instead of manual
  staff "advance status" clicks.
- Swap the demo staff-driven status advance for a real restaurant dashboard app.
