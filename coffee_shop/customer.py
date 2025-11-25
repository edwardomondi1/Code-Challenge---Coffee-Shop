class Customer:
    """Represents a customer who can create orders."""

    _all: list["Customer"] = []

    def __init__(self, name):
        self.name = name
        Customer._all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("name must be a string")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("name must be between 1 and 15 characters")
        self._name = value

    def orders(self):
        from coffee_shop.order import Order

        return [o for o in Order.all() if o.customer is self]

    def coffees(self):
        seen = []
        for o in self.orders():
            if o.coffee not in seen:
                seen.append(o.coffee)
        return seen

    def create_order(self, coffee, price):
        from coffee_shop.order import Order

        return Order(self, coffee, price)

    @classmethod
    def all(cls):
        return list(cls._all)

    @classmethod
    def most_aficionado(cls, coffee):
        # Return the customer who has spent the most on the given coffee
        customers = cls.all()
        best = None
        best_amount = 0.0
        for c in customers:
            total = sum(o.price for o in c.orders() if o.coffee is coffee)
            if total > best_amount:
                best_amount = total
                best = c
        return best

    def __repr__(self):
        return f"<Customer {self.name}>"
