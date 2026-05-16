from decimal import Decimal


def test_decimal_money_math_is_exact_for_order_gross_amount() -> None:
    quantity = Decimal("3.000000000000")
    price = Decimal("123.45000000")

    assert quantity * price == Decimal("370.35000000000000000000")
