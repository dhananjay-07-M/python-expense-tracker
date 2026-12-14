
class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (f"{self.date:<12} {self.category:<12} "
                f"{self.description:<22} {self.amount:>8.2f}")


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = expenses or []

    def total_spent(self):
        return sum(e.amount for e in self.expenses)

    def totals_by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def biggest_expense(self):
        return max(self.expenses, key=lambda e: e.amount, default=None)

    def add_expense(self, expense):
        self.expenses.append(expense)

    def search(self, keyword):
        return [
            e for e in self.expenses
            if keyword.lower() in e.description.lower()
        ]
