import json
import csv
import os
from finance_tracker.expense import Expense

DATA_FILE = "data/expenses.json"
BACKUP_DIR = "data/backup/"
EXPORT_DIR = "data/exports/"


def load_expenses():
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            for item in data:
                expenses.append(Expense(**item))
    except Exception:
        print("Error loading data. Using empty list.")

    return expenses


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump([e.to_dict() for e in expenses], f, indent=4)


def backup_data():
    os.makedirs(BACKUP_DIR, exist_ok=True)
    with open(DATA_FILE, "r") as src:
        with open(BACKUP_DIR + "expenses_backup.json", "w") as dst:
            dst.write(src.read())


def export_to_csv(expenses):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    with open(EXPORT_DIR + "expenses.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["date", "amount", "category", "description"]
        )
        writer.writeheader()
        for e in expenses:
            writer.writerow(e.to_dict())