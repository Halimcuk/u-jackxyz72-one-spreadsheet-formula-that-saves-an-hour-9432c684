import os

ENTRY = """Duplicate-payment hunter: one cell, 4,800 rows

Friday 16:40, payment run 17:00, AP export: A Vendor, B Date, C Amount. Paste in D2, fill down:

=IF(SUMPRODUCT(($A$2:$A$4801=A2)*(ABS($B$2:$B$4801-B2)<=7)*($C$2:$C$4801=C2))>1,"⚠ possible duplicate","")

Vendor | Date | Amount | Result
Acme Parts | 4 Dec | 1,250 | ⚠ possible duplicate
Acme Parts | 9 Dec | 1,250 | ⚠ possible duplicate
Beta Print | 9 Dec | 1,250 | (blank)
Acme Parts | 18 Dec | 1,250 | (blank)

Use before every payment run: same vendor + amount within 7 days usually means an invoice entered twice. Filter D, check only flags, skip an hour of eyeballing 4,800 rows.

Error checklist:
- Text traps: #VALUE! = a B date is text; a text amount never matches its number. Convert B/C to real dates/numbers.
- Blank rows match each other and flag; delete them first.
- Past row 4801 is invisible; extend all 3 ranges together.
- Weekly rent (exactly 7 days) flags too; check the invoice number before deleting.
"""


def output_dir():
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
