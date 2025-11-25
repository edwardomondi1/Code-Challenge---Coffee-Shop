# Coffee Shop — Domain Modeling (Python)

This project models a Coffee Shop domain with three main classes: `Customer`, `Coffee`, and `Order`.

Quick start

- Create project directory and virtual environment (pipenv):

```bash
pipenv install
pipenv shell
pipenv install pytest
```

- Run tests:

```bash
pytest -q
```

Package layout

- `coffee_shop/customer.py` — `Customer` class
- `coffee_shop/coffee.py` — `Coffee` class
- `coffee_shop/order.py` — `Order` class
- `coffee_shop/debug.py` — small demo runner
- `tests/` — pytest test suite

Design notes

- Class-level lists (`_all`) are used as the single source of truth for instances.
- Relationships are computed by filtering `Order.all()`.
- Input validation raises `TypeError` or `ValueError` for invalid inputs.

If you'd like, I can also add a `Pipfile` and help run tests locally.
