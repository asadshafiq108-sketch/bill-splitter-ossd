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
def split_by_fractions(total, fractions):
    parts = [Fraction(f) for f in fractions]
    if sum(parts) != 1:
        raise ValueError("Parts must add up to 1.")

    shares = [
        to_money(total * part.numerator / part.denominator)
        for part in parts
    ]
    shares[-1] += total - sum(shares)
    return shares


if __name__ == "__main__":
    bill = Decimal(input("Bill amount (Rs): "))
    tip = input("Tip percent (e.g. 10): ")
    people = int(input("How many friends? "))

    total = add_tip(bill, tip)
    shares = split_equally(total, people)

    print(f"Total with tip: Rs {total:.2f}")
    for friend, share in enumerate(shares, start=1):
        print(f"Friend {friend} pays Rs {share:.2f}")
    print(f"Check: shares add up to Rs {sum(shares):.2f}")

    parts = ["1/2", "1/3", "1/6"]
    print("Uneven split example:")
    for part, share in zip(parts, split_by_fractions(total, parts)):
        print(f"{part} -> Rs {share:.2f}")