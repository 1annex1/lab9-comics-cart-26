from decimal import Decimal
import pytest
from cart import add_item, set_quantity, remove_item, total


def test_add_and_total():
    cart = {}
    add_item(cart, "Spider-Man #1", "9.99", 2)
    assert total(cart) == Decimal("19.98")


def test_quantity_zero_on_add():
    with pytest.raises(ValueError):
        add_item({}, "X-Men #1", "5.00", 0)


def test_quantity_negative_on_set():
    cart = {}
    add_item(cart, "Batman #1", "4.50", 1)
    with pytest.raises(ValueError):
        set_quantity(cart, "Batman #1", -1)


def test_remove_item():
    cart = {}
    add_item(cart, "Hellboy", "12.00", 1)
    remove_item(cart, "Hellboy")
    assert cart == {}


def test_remove_missing():
    with pytest.raises(KeyError):
        remove_item({}, "Missing")