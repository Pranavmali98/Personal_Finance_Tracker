from collections import defaultdict


def monthly_report(expenses, year, month):
    total = 0
    print(f"\nMonthly Report: {year}-{month}")
    print("-" * 40)

    for e in expenses:
        if e.date.year == year and e.date.month == month:
            print(f"{e.date} | {e.category} | ₹{e.amount}")
            total += e.amount

    print("-" * 40)
    print(f"Total: ₹{total}")


def category_report(expenses):
    data = defaultdict(float)
    for e in expenses:
        data[e.category] += e.amount

    print("\nCategory Breakdown")
    print("-" * 40)
    for cat, amt in data.items():
        print(f"{cat.capitalize():15} ₹{amt}")