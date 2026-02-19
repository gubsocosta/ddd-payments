import pytest

from application.value_objects.currency import Currency
from application.value_objects.money import Money

@pytest.mark.unit
def test_should_fail_to_create_money_with_negative_amount():
    with pytest.raises(ValueError) as exc:
        Money(-10, Currency('USD'))

    assert "Value cannot be negative" in str(exc.value)

@pytest.mark.unit
def test_should_create_money_with_valid_amount():
    money = Money(100, Currency('USD'))

    assert money.amount == 100
    assert money.currency.code == 'USD'

@pytest.mark.unit
def test_should_create_money_with_zero_amount():
    money = Money(0, Currency('USD'))

    assert money.amount == 0
    assert money.currency.code == 'USD'