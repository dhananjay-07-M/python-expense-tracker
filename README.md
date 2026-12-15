# Python Expense Tracker

A Python-based Expense Tracker developed as part of the SkillMe Python Internship. This project helps users manage daily expenses, calculate spending summaries, search records, and export reports.

## Features

### Week 1
- Display all expenses.
- Calculate total spending.
- Show category-wise expenses.
- Identify the biggest expense.
- Read expense records from CSV.

### Week 2
- Object-Oriented Programming using Python classes.
- Separate modules using `tracker.py` and `storage.py`.
- Add new expenses.
- Validate expense amounts.
- Handle invalid and missing CSV values.
- Remove unnecessary spaces from categories.
- Count skipped invalid rows.
- Search expenses by description (case-insensitive).
- Export category-wise reports to JSON.

### Week 3
- Replaced CSV-based storage with SQLite database.
- Created `expenses.db` automatically using Python's built-in `sqlite3` module.
- Created an `expenses` table using SQL.
- Added expenses using SQL `INSERT`.
- Retrieved expense records using SQL `SELECT`.
- Calculated category-wise totals using `GROUP BY`.
- Imported existing CSV records into SQLite.
- Added command-line arguments using `argparse`.
- Implemented `import`, `summary`, and `add` subcommands.
- Added monthly expense filtering using `--month`.
- Handled missing files, incorrect CSV columns, and invalid amounts.
- Implemented friendly error messages.

## Technologies Used

- Python 3
- SQLite3
- SQL
- CSV File Handling
- JSON
- argparse
- Object-Oriented Programming (OOP)
- Lists and Dictionaries
- Functions and Modules
- Exception Handling

## Project Structure

```text
expense_tracker/
│
├── main.py
├── tracker.py
├── db.py
├── storage.py
├── README.md
├── .gitignore
├── report.json
│
└── data/
    └── expenses.csv
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/dhananjay-07-M/python-expense-tracker.git
```

### 2. Navigate to the project folder

```bash
cd python-expense-tracker
```

### 3. Import CSV Data

```bash
python main.py import data/expenses.csv
```

### 4. Display Expense Summary

```bash
python main.py summary
```

### 5. Display Monthly Summary

```bash
python main.py summary --month 2025-03
```

### 6. Add a New Expense

```bash
python main.py add
```

## Database

The project uses SQLite to store expense records permanently.

**Database:** `expenses.db`

**Table:** `expenses`

The database stores:
- ID
- Date
- Category
- Description
- Amount

The database is automatically created when the application runs.

## Error Handling

- Missing CSV file.
- Incorrect CSV column names.
- Invalid expense amounts.
- Missing required values.
- Invalid user input.

## Author

**Dhananjay M**
