
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter expense amount: ₹"))
        category = input("Enter category: ")
        description = input("Enter description: ")

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses.append(expense)
        save_expenses(expenses)
        print("\nExpense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return

    print("\n--- EXPENSE HISTORY ---")
    for i, expense in enumerate(expenses, 1):
        print(f"\n{i}. Date: {expense['date']}")
        print(f"   Category: {expense['category']}")
        print(f"   Description: {expense['description']}")
        print(f"   Amount: ₹{expense['amount']:.2f}")


def show_summary(expenses):
    total = sum(item["amount"] for item in expenses)

    print("\n--- EXPENSE SUMMARY ---")
    print(f"Total expenses: ₹{total:.2f}")
    print(f"Number of transactions: {len(expenses)}")

    categories = {}

    for item in expenses:
        category = item["category"]
        categories[category] = categories.get(category, 0) + item["amount"]

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== SMART EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
