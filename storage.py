
import csv
import json
from pathlib import Path
from tracker import Expense

def load_expenses(path):
    expenses = []
    skipped = 0

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                date = (row.get("date") or "").strip()
                category = (row.get("category") or "").strip()
                description = (row.get("description") or "").strip()
                amount = (row.get("amount") or "").strip()

                if not date or not category or not description:
                    raise ValueError("Missing field")

                value = float(amount)
                if value <= 0:
                    raise ValueError("Invalid amount")

                expenses.append(
                    Expense(date, category, description, value)
                )

            except (ValueError, TypeError):
                skipped += 1

    return expenses, skipped


def append_expense(path, expense):
    file_exists = Path(path).exists()
    needs_header = not file_exists or Path(path).stat().st_size == 0

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if needs_header:
            writer.writerow(["date", "category", "description", "amount"])

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(path, tracker):
    report = {
        "total_spent": tracker.total_spent(),
        "category_totals": tracker.totals_by_category()
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
