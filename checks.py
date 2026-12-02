import sys

import store

failures = 0


def check(label, condition):
    global failures
    if condition:
        print("PASS", label)
    else:
        print("FAIL", label)
        failures += 1


def valid_product(product):
    return (
        isinstance(product, dict)
        and isinstance(product.get("title"), str)
        and isinstance(product.get("price"), int)
        and isinstance(product.get("in_stock"), bool)
    )


check(
    "products: exactly 5 with a title, price, and in_stock",
    len(store.products) == 5 and all(valid_product(p) for p in store.products),
)

check(
    "products: at least one sold-out item",
    any(not p["in_stock"] for p in store.products),
)

cart = []
added = store.add_to_cart(store.products[0], cart)
check("add_to_cart: in-stock product is added", bool(added) and len(cart) == 1)

cart = []
store.add_to_cart(store.products[0], cart)
refused = store.add_to_cart(store.products[2], cart)
check(
    "add_to_cart: sold-out product refused, cart unchanged",
    not refused and len(cart) == 1,
)

cart = []
store.add_to_cart(store.products[0], cart)
store.add_to_cart(store.products[1], cart)
expected_total = store.products[0]["price"] + store.products[1]["price"]
check("cart_total: sums item prices", store.cart_total(cart) == expected_total)

check("apply_discount: SALE10 takes 10% off", store.apply_discount(200, "SALE10") == 180.0)

check("apply_discount: unknown code leaves total unchanged", store.apply_discount(200, "NOPE") == 200)

if failures:
    print(f"FAILED: {failures} check(s) did not pass")
    sys.exit(1)

print("All checks passed")
