from .models import Customer, Order


def get_customer(user):
    """Every logged-in user gets a Customer record (also admins created with createsuperuser)."""
    customer, _ = Customer.objects.get_or_create(
        user=user, defaults={"name": user.get_full_name() or user.username, "email": user.email}
    )
    return customer


def cartData(request):
    if request.user.is_authenticated:
        customer = get_customer(request.user)
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items
    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]
    return {"cartItems": cartItems, "items": items, "order": order}
