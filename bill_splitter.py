from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def to_money(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def add_tip(bill, tip_percent):
    return to_money(bill * (1 + Decimal(tip_percent) / 100))
def split_equally(total, people):
    if people < 1:
        raise ValueError("Enter at least one friend.")

    paisa = int(total * 100)
    each, leftover = divmod(paisa, people)

    shares = []
    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(Decimal(each + extra) / 100)
    return shares