
def add_expense():
    name = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("Please enter a valid amount.")
        return

    with open("expenses.txt", "a") as file:
        file.write(f"{name},{amount}\n")

    print("Expense saved successfully!")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        total = 0

        print("\n===== YOUR EXPENSES =====")

        for expense in expenses:
            name, amount = expense.strip().split(",")
            amount = float(amount)

            print(f"{name}: ₹{amount:.2f}")
            total += amount

        print("-------------------------")
        print(f"Total Expense: ₹{total:.2f}")

    except FileNotFoundError:
        print("No expenses recorded yet.")


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
