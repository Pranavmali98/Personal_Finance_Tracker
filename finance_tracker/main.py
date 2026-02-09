from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import (
    load_expenses, save_expenses,
    backup_data, export_to_csv
)
from finance_tracker.reports import monthly_report, category_report
from finance_tracker.utils import safe_int


class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()
        self.manager.expenses = load_expenses()

    def run(self):
        while True:
            print("\n1.Add  \n2.View  \n3.Search  \n4.Report  \n5.Category")
            print("6.Export CSV  \n7.Backup  \n0.Exit")

            choice = input("Choice: ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view()
            elif choice == "3":
                self.search()
            elif choice == "4":
                self.report()
            elif choice == "5":
                category_report(self.manager.all())
            elif choice == "6":
                export_to_csv(self.manager.all())
                print("Exported to CSV")
            elif choice == "7":
                backup_data()
                print("Backup created")
            elif choice == "0":
                save_expenses(self.manager.all())
                break

    def add_expense(self):
        try:
            e = Expense(
                input("Date YYYY-MM-DD: "),
                input("Amount: "),
                input("Category: "),
                input("Description: ")
            )
            self.manager.add(e)
            save_expenses(self.manager.all())
        except Exception as err:
            print(err)

    def view(self):
        for i, e in enumerate(self.manager.all()):
            print(i, e.date, e.category, e.amount)

    def search(self):
        cat = input("Category: ")
        for e in self.manager.search_by_category(cat):
            print(e.date, e.amount)

    def report(self):
        year = safe_int("Year: ")
        month = safe_int("Month: ")
        if year and month:
            monthly_report(self.manager.all(), year, month)