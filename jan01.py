
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

def add_expense():
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d"),
            category,
            description,
            amount
        ])

    print("Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, "r", newline="") as file:
        records = list(csv.DictReader(file))

    if not records:
        print("No expenses recorded.")
        return

    print("\n----- EXPENSE HISTORY -----")
    for item in records:
        print(
            f"{item['Date']} | {item['Category']} | "
            f"{item['Description']} | ₹{item['Amount']}"
        )

def show_summary():
    with open(FILE_NAME, "r", newline="") as file:
        records = list(csv.DictReader(file))

    if not records:
        print("No expenses available.")
        return

    total = sum(float(item["Amount"]) for item in records)
    highest = max(records, key=lambda x: float(x["Amount"]))

    print("\n----- EXPENSE SUMMARY -----")
    print(f"Total Expenses: ₹{total:.2f}")
    print(f"Number of Expenses: {len(records)}")
    print(
        f"Highest Expense: {highest['Description']} "
        f"(₹{float(highest['Amount']):.2f})"
    )

def main():
    initialize_file()

    while True:
        print("\n===== SMART EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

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
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
