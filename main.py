
from pathlib import Path
from tracker import Expense, ExpenseTracker
from storage import load_expenses, append_expense, export_report

BASE = Path(__file__).parent
CSV_PATH = BASE / "data" / "expenses.csv"
REPORT_PATH = BASE / "report.json"


def main():
    expenses, skipped = load_expenses(CSV_PATH)
    tracker = ExpenseTracker(expenses)

    print("Expense Tracker")
    print("Loaded:", len(expenses), "expenses")
    print("Skipped rows:", skipped)
    print("Total spent:", tracker.total_spent())

    while True:
        print("\n1. Show all expenses")
        print("2. Category totals")
        print("3. Biggest expense")
        print("4. Add expense")
        print("5. Search")
        print("6. Export report")
        print("7. Quit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            for e in tracker.expenses:
                print(e)

        elif choice == "2":
            for category, amount in tracker.totals_by_category().items():
                print(f"{category:<15} {amount:.2f}")
            print("Total:", tracker.total_spent())

        elif choice == "3":
            biggest = tracker.biggest_expense()
            print(biggest if biggest else "No expenses found.")

        elif choice == "4":
            try:
                date = input("Date (YYYY-MM-DD): ").strip()
                category = input("Category: ").strip()
                description = input("Description: ").strip()
                amount = float(input("Amount: "))

                if not date or not category or not description:
                    raise ValueError("Fields cannot be empty")

                if amount <= 0:
                    raise ValueError("Amount must be positive")

                expense = Expense(date, category, description, amount)
                append_expense(CSV_PATH, expense)
                tracker.add_expense(expense)

                print("Expense added successfully!")

            except ValueError as error:
                print("Invalid input:", error)

        elif choice == "5":
            keyword = input("Enter description keyword: ").strip()
            results = tracker.search(keyword)

            if results:
                for e in results:
                    print(e)
            else:
                print("No matching expenses found.")

        elif choice == "6":
            export_report(REPORT_PATH, tracker)
            print("Report exported to report.json")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
