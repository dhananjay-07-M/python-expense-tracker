
import argparse
from tracker import ExpenseTracker


def main():

    parser = argparse.ArgumentParser(
        description="Python Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("path")

    # Summary command
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month")

    # Add command
    subparsers.add_parser("add")

    args = parser.parse_args()

    tracker = ExpenseTracker()

    try:

        if args.command == "import":

            imported, skipped = tracker.import_csv(args.path)

            print(
                f"Import completed: {imported} imported, "
                f"{skipped} skipped."
            )

        elif args.command == "summary":

            expenses = tracker.summary(args.month)

            if not expenses:
                print("No expenses found.")
                return

            print("\nExpense Summary")

            if args.month:
                print("Month:", args.month)

            print("-------------------------")

            total = 0

            for category, amount in expenses:
                print(f"{category}: Rs. {amount:.2f}")
                total += amount

            print("-------------------------")
            print(f"Total: Rs. {total:.2f}")

        elif args.command == "add":

            date = input("Enter date (YYYY-MM-DD): ").strip()
            category = input("Enter category: ").strip()
            description = input("Enter description: ").strip()
            amount = float(input("Enter amount: "))

            if not date or not category:
                raise ValueError("Date and category are required.")

            tracker.add(date, category, description, amount)

            print("Expense added successfully.")

    except (ValueError, FileNotFoundError, PermissionError, OSError) as e:
        print(f"Error: {e}")

    except Exception as e:
        print(f"Error: Unable to complete operation ({e}).")


if __name__ == "__main__":
    main()
