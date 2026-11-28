
import csv
from datetime import datetime

expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")

    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Enter a valid amount!")
        return

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")


def show_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(expense)


def category_total():
    totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = expense["Amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\nCategory-wise Spending:")
    for category, total in totals.items():
        print(category, ":", total)


def save_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Category", "Amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved to expenses.csv!")


while True:
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Category-wise Total")
    print("4. Save to CSV")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        category_total()
    elif choice == "4":
        save_csv()
    elif choice == "5":
        save_csv()
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
