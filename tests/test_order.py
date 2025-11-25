from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order
import pytest


def setup_clear():
    Customer._all.clear()
    Coffee._all.clear()
    Order._all.clear()


def test_order_basic():
    setup_clear()
    c = Customer("Alice")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 3.5)
    assert o.customer is c
    assert o.coffee is coffee
    assert isinstance(o.price, float) and o.price == 3.5


def test_invalid_price():
    setup_clear()
    c = Customer("Bob")
    coffee = Coffee("Mocha")
    with pytest.raises(ValueError):
        Order(c, coffee, 0.5)
    with pytest.raises(ValueError):
        Order(c, coffee, 11)
    with pytest.raises(TypeError):
        Order(c, coffee, "free")
