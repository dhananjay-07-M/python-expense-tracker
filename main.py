
import csv
from pathlib import Path

def load_expenses(path):
    with open(path, newline="", encoding="utf-8") as file:
        expenses = list(csv.DictReader(file))
    for e in expenses:
        e["amount"] = float(e["amount"])
    return expenses


def total_spent(expenses):
    return sum(e["amount"] for e in expenses)


def totals_by_category(expenses):
    totals = {}
    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0) + e["amount"]
    return totals


def biggest_expense(expenses):
    return max(expenses, key=lambda e: e["amount"], default=None)


def main():
    path = Path(__file__).parent / "data" / "expenses.csv"
    expenses = load_expenses(path)

    print("Total spent:", total_spent(expenses))

    while True:
        print("\n1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        choice = input("Enter choice: ")

        if choice == "1":
            print(f'{"DATE":<12} {"CATEGORY":<12} {"DESCRIPTION":<22} {"AMOUNT":>8}')
            for e in expenses:
                print(f'{e["date"]:<12} {e["category"]:<12} {e["description"]:<22} {e["amount"]:>8.2f}')

        elif choice == "2":
            for cat, amount in totals_by_category(expenses).items():
                print(f"{cat:<12} {amount:>8.2f}")
            print(f'{"Total":<12} {total_spent(expenses):>8.2f}')

        elif choice == "3":
            e = biggest_expense(expenses)
            if e:
                print("Biggest expense:", e)
            else:
                print("No expenses found.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
