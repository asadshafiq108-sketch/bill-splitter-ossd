from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def to_money(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def add_tip(bill, tip_percent):
    return to_money(bill * (1 + Decimal(tip_percent) / 100))