products = [
    {"title": "Notebook", "price": 120, "in_stock": True},
    {"title": "Pen Pack", "price": 60, "in_stock": True},
    {"title": "Backpack", "price": 1500, "in_stock": False},
    {"title": "Water Bottle", "price": 350, "in_stock": True},
    {"title": "Laptop", "price": 45000, "in_stock": True},
]


def add_to_cart(product, cart):
    if not product["in_stock"]:
        return False
    cart.append(product)
    return True


def cart_total(cart):
    total = 0
    for product in cart:
        total += product["price"]
    return total


def apply_discount(total, code):
    if code == "SALE10":
        return total - (total * 10 / 100)
    return total
