from application.value_objects.currency import Currency


class Money:
    def __init__(self, value: float, currency: Currency):
        if value < 0:
            raise ValueError("Value cannot be negative")
        self._amount = value
        self._currency = currency

    @property
    def amount(self):
        return self._amount

    @property
    def currency(self):
        return self._currency