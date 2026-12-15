
import csv
import os
from collections import defaultdict
from datetime import datetime

FILE = "expenses.csv"

def initialize():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d"),
            category,
            amount,
            description
        ])

    print("Expense added successfully!")

def view_expenses():
    with open(FILE, "r", newline="") as f:
        rows = list(csv.reader(f))

    if len(rows) <= 1:
        print("No expenses recorded.")
        return

    print("\n--- EXPENSE HISTORY ---")
    for row in rows[1:]:
        print(row)

def show_summary():
    totals = defaultdict(float)

    with open(FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            totals[row["Category"]] += float(row["Amount"])

    print("\n--- EXPENSE SUMMARY ---")
    grand_total = sum(totals.values())

    for category, amount in totals.items():
        print(f"{category}: ₹{amount:.2f}")

    print(f"\nTotal Expenses: ₹{grand_total:.2f}")

def main():
    initialize()

    while True:
        print("\n===== SMART EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
