
import datetime

expenses = []

def add_expense():
    name = input("Enter expense name: ")
    
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive!")
            return

        date = datetime.date.today()

        expenses.append({
            "name": name,
            "amount": amount,
            "date": str(date)
        })

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n------ EXPENSE HISTORY ------")

    for expense in expenses:
        print(
            expense["date"],
            "|",
            expense["name"],
            "| ₹",
            expense["amount"]
        )

def total_expenses():
    total = sum(item["amount"] for item in expenses)
    print("\nTotal Expenses: ₹", round(total, 2))

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")
