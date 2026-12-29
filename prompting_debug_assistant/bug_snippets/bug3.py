#!/usr/bin/env python3
"""Compute the total price of an order from a price list."""

PRICES = {"coffee": 4.5, "tea": 3.0, "cake": 5.25}


def order_total(order):
    """Return the total price of an order.

    order is a list of (product, quantity) tuples. Unknown products
    must be reported to the caller in one clear error message.
    """
    total = 0
    for product, quantity in order:
        total += PRICES[product] * quantity
    return total


if __name__ == "__main__":
    print(order_total([("coffee", 2), ("tea", 1)]))
    print(order_total([("coffee", 1), ("juice", 2)]))
