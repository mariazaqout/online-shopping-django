# Online Shopping Website (Django)

An e-commerce website built with Django where customers can browse products, manage a cart and place orders.

## Features

- Product list, product pages with features and customer reviews
- Search products by name
- Cart: add and remove items (works for guests with a cookie cart, and for logged-in customers)
- Checkout with shipping details and payment method
- Order tracker with order status updates (customers only see their own orders)
- Registration, login, logout and change password
- Contact form (for guests and logged-in customers)
- Manage products, features, orders and order updates from the Django admin

## Tech stack

Python · Django · SQLite · Bootstrap · JavaScript

## Getting started

```bash
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

> For anything beyond local development, set the `DJANGO_SECRET_KEY` environment variable and `DJANGO_DEBUG=False`.

Add products (with images) from the Django admin at `/admin/`.
