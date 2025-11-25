from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order


def setup_clear():
    Customer._all.clear()
    Coffee._all.clear()
    Order._all.clear()


def test_create_order_and_relationships():
    setup_clear()
    c = Customer("Tam")
    coffee = Coffee("Espresso")
    o = c.create_order(coffee, 4.0)
    assert o in c.orders()
    assert o in coffee.orders()
    assert coffee in c.coffees()


def test_most_aficionado():
    setup_clear()
    latte = Coffee("Latte")

    c1 = Customer("Amy")
    c2 = Customer("Ben")

    c1.create_order(latte, 3.0)
    c1.create_order(latte, 4.0)
    c2.create_order(latte, 5.0)

    winner = Customer.most_aficionado(latte)
    assert winner is c1
