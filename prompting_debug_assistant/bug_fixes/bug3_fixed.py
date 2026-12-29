#!/usr/bin/env python3
"""Compute the total price of an order from a price list."""

PRICES = {"coffee": 4.5, "tea": 3.0, "cake": 5.25}


def order_total(order):
    """Return the total price of an order.

    order is a list of (product, quantity) tuples. Unknown products
    raise a ValueError that lists all of them.
    """
    unknown = [product for product, _ in order if product not in PRICES]
    if unknown:
        raise ValueError("Unknown products: " + ", ".join(unknown))

    total = 0
    for product, quantity in order:
        total += PRICES[product] * quantity
    return total


if __name__ == "__main__":
    print(order_total([("coffee", 2), ("tea", 1)]))
    try:
        print(order_total([("coffee", 1), ("juice", 2)]))
    except ValueError as error:
        print(error)
