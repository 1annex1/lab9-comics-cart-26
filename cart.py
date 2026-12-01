from decimal import Decimal, ROUND_HALF_UP
from typing import Dict


def _money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def add_item(cart: Dict[str, dict], title: str, price: str, quantity: int) -> None:
    if quantity <= 0:
        raise ValueError("quantity must be > 0")
    unit = _money(Decimal(price))
    if title in cart:
        cart[title]["quantity"] += quantity
    else:
        cart[title] = {"price": unit, "quantity": quantity}


def set_quantity(cart: Dict[str, dict], title: str, quantity: int) -> None:
    if title not in cart:
        raise KeyError(title)
    if quantity <= 0:
        raise ValueError("quantity must be > 0")
    cart[title]["quantity"] = quantity


def remove_item(cart: Dict[str, dict], title: str) -> None:
    if title not in cart:
        raise KeyError(title)
    del cart[title]


def total(cart: Dict[str, dict]) -> Decimal:
    amount = sum((item["price"] * item["quantity"] for item in cart.values()), Decimal("0"))
    return _money(amount)