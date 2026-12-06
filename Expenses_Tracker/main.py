
import json
import os

# Store all expenses
expenses = []


# Load existing expenses
def load_expenses():

    if os.path.exists("expenses.json"):

        with open("expenses.json", "r") as file:
            return json.load(file)

    return []


# Save expenses to JSON file
def save_expenses():

    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():

    name = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses()

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():

    if not expenses:
        print("\nNo expenses found!")
        return

    print("\n========== ALL EXPENSES ==========")

    for index, expense in enumerate(expenses, start=1):

        print(f"\nExpense #{index}")
        print("Name:", expense["name"])
        print("Amount:", expense["amount"], "SAR")
        print("Category:", expense["category"])


# Calculate total expenses
def total_expenses():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses:", round(total, 2), "SAR")


# Filter expenses by category
def filter_expenses():

    category = input("Enter category to search: ")

    found = False

    for expense in expenses:

        if expense["category"].lower() == category.lower():

            print("\nName:", expense["name"])
            print("Amount:", expense["amount"], "SAR")
            print("Category:", expense["category"])

            found = True

    if not found:
        print("\nNo expenses found in this category!")


# Main application
def main():

    global expenses

    expenses = load_expenses()

    while True:

        print("\n================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Filter Expenses")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            total_expenses()

        elif choice == "4":

            filter_expenses()

        elif choice == "5":

            print("\nThank you for using Expense Tracker!")
            break

        else:

            print("\nInvalid choice! Please try again.")


# Run application
if __name__ == "__main__":
    main()
