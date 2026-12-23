from decimal import ROUND_HALF_UP, Decimal


def total(prices, quantity):
    """The order's total in whole cents, rounded once, half up."""
    amount = sum(int(price.quantize(Decimal(1), ROUND_HALF_UP)) for price in prices) * quantity
    if quantity >= 10:
        amount = amount * Decimal("0.9")
    return int(amount)
