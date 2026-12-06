"""Personal Expense Tracker using CSV storage"""
import csv
from pathlib import Path
from datetime import datetime

FILE = Path("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

def ensure_file():
    if not FILE.exists():
        with FILE.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()

def load_expenses():
    ensure_file()
    with FILE.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add_expense():
    date = input("Date (YYYY-MM-DD, blank for today): ").strip()
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid date and positive number.")
        return
    category = input("Category (Food/Travel/Bills/etc.): ").strip() or "Other"
    description = input("Description: ").strip()
    ensure_file()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow({
            "date": date, "category": category,
            "description": description, "amount": f"{amount:.2f}"
        })
    print("Expense saved.")

def show_expenses(rows=None):
    rows = load_expenses() if rows is None else rows
    if not rows:
        print("No expenses found.")
        return
    print("\nDATE         CATEGORY       DESCRIPTION                 AMOUNT")
    print("-" * 70)
    for row in rows:
        print(f"{row['date']:<12} {row['category']:<14} {row['description'][:25]:<27} ₹{float(row['amount']):.2f}")

def filter_expenses():
    rows = load_expenses()
    category = input("Category to filter (blank = all): ").strip().lower()
    month = input("Month YYYY-MM (blank = all): ").strip()
    filtered = [
        r for r in rows
        if (not category or r["category"].lower() == category)
        and (not month or r["date"].startswith(month))
    ]
    show_expenses(filtered)

def summary():
    rows = load_expenses()
    if not rows:
        print("No expenses to summarize.")
        return
    totals = {}
    for row in rows:
        category = row["category"]
        totals[category] = totals.get(category, 0) + float(row["amount"])
    print("\n--- Category Summary ---")
    for category, amount in sorted(totals.items()):
        print(f"{category}: ₹{amount:.2f}")
    print(f"Total expenses: ₹{sum(totals.values()):.2f}")

def main():
    ensure_file()
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add expense\n2. View expenses\n3. Filter expenses")
        print("4. Category summary\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1": add_expense()
        elif choice == "2": show_expenses()
        elif choice == "3": filter_expenses()
        elif choice == "4": summary()
        elif choice == "5": print("Goodbye!"); break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
