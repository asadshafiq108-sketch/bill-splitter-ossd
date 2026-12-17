from decimal import Decimal
from bill_splitter import add_tip, to_money

# E1 — predict each result, then run
print(7 / 2)
print(7 // 2)
print(-7 // 2)
print(7 % 3)
print(divmod(17, 5))
print(2 ** 100)

# E2 — demonstrate the missing paisa
share = round(100 / 3, 2)
print(f"Each pays Rs {share:.2f}")
print(f"Collected Rs {share * 3:.2f}")
print(f"Missing Rs {100 - share * 3:.2f}")

# E3 — apply 16% tax before calculating the 10% tip
bill = Decimal("1000")
taxed_bill = to_money(bill * Decimal("1.16"))
print(add_tip(taxed_bill, "10"))

# E4 — compare the two Decimal inputs
print(Decimal(0.1))
print(Decimal("0.1"))