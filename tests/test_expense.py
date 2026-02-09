from finance_tracker.expense import Expense

def test_expense_creation():
    e = Expense("2024-01-01", 100, "food", "lunch")
    assert e.amount == 100