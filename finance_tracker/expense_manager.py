class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def delete(self, index):
        if 0 <= index < len(self.expenses):
            self.expenses.pop(index)

    def search_by_category(self, category):
        return [e for e in self.expenses if e.category == category.lower()]

    def search_by_month(self, year, month):
        return [
            e for e in self.expenses
            if e.date.year == year and e.date.month == month
        ]

    def all(self):
        return self.expenses