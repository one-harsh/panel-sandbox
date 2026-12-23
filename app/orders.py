from decimal import ROUND_HALF_UP, Decimal


def total(prices, quantity):
    """The order's total in whole cents, rounded once, half up."""
    amount = sum(prices) * Decimal(quantity)
    return int(amount.quantize(Decimal(1), ROUND_HALF_UP))
