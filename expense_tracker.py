import json
import os
from datetime import datetime

EXPENSES_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(EXPENSES_FILE):
        return []

    with open(EXPENSES_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(EXPENSES_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    title = input("Enter expense title: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expense = {
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfully.\n")


def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses recorded.\n")
        return

    print("\nExpense Records")
    print("---------------")

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['title']}")
        print(f"   Category: {expense['category']}")
        print(f"   Amount: {expense['amount']}")
        print(f"   Date: {expense['date']}")
        print()


def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


def report_by_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


def show_report(expenses):
    if len(expenses) == 0:
        print("No expenses available for reporting.\n")
        return

    total_spent = calculate_total(expenses)
    category_totals = report_by_category(expenses)

    print("\nExpense Report")
    print("--------------")
    print(f"Total Spent: {round(total_spent, 2)}")
    print()

    print("Spending by Category")
    print("--------------------")

    for category, total in category_totals.items():
        print(f"{category}: {round(total, 2)}")

    print()


def delete_expense(expenses):
    view_expenses(expenses)

    if len(expenses) == 0:
        return

    expense_number = int(input("Enter expense number to delete: "))

    if 1 <= expense_number <= len(expenses):
        removed_expense = expenses.pop(expense_number - 1)

        save_expenses(expenses)

        print(f"{removed_expense['title']} deleted successfully.\n")
    else:
        print("Invalid expense number.\n")


def main():
    expenses = load_expenses()

    while True:
        print("Expense Tracker")
        print("---------------")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Show Report")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("Select an option: ")

        print()

        if choice == "1":
            view_expenses(expenses)

        elif choice == "2":
            add_expense(expenses)

        elif choice == "3":
            show_report(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            print("Exiting Expense Tracker.")
            break

        else:
            print("Invalid option.\n")


main()
