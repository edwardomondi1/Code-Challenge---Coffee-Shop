from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order


def setup_clear():
    Customer._all.clear()
    Coffee._all.clear()
    Order._all.clear()


def test_coffee_stats_and_customers():
    setup_clear()
    latte = Coffee("Latte")
    alice = Customer("Alice")
    bob = Customer("Bob")

    alice.create_order(latte, 3.5)
    bob.create_order(latte, 4.5)
    alice.create_order(latte, 5.0)

    assert latte.num_orders() == 3
    avg = latte.average_price()
    assert abs(avg - ((3.5 + 4.5 + 5.0) / 3)) < 1e-9

    customers = latte.customers()
    assert alice in customers
    assert bob in customers
    # alice only appears once
    assert customers.count(alice) == 1
