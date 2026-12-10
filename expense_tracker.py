
import csv
import math
from datetime import datetime
expenses = []
def validate_date(date):
    try:
        return datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d") == date
    except ValueError:
        return False
def validate_amount(amount):
    try:
        value = float(amount)
        return math.isfinite(value) and value > 0
    except ValueError:
        return False

def add_expense():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")
        if validate_date(date):
            break
        print("Invalid date! Please try again.")

    while True:
        category = input("Enter category: ").strip().title()
        if category:
            break
        print("Category cannot be empty!")

    while True:
        amount = input("Enter amount: ")
        if validate_amount(amount):
            amount = float(amount)
            break
        print("Invalid amount! Enter a positive number.")

    expense = {
        "Date": date,
        "Category": category,
        "Amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")

def show_totals():
    totals = {}

    for expense in expenses:
        category = expense["Category"]
        amount = expense["Amount"]
        totals[category] = totals.get(category, 0) + amount

    print("\n CATEGORY TOTALS ")

    for category, total in totals.items():
        print(f"{category}: Rs.{total:.2f}")

    print(f"Total Spending: Rs.{sum(totals.values()):.2f}")

def save_to_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["Date", "Category", "Amount"]
        )
        writer.writeheader()
        writer.writerows(expenses)

    print("\nExpenses saved to expenses.csv")

print(" EXPENSE TRACKER ")

while True:
    add_expense()

    choice = input("\nAdd another expense? (yes/no): ")
    if choice.lower().strip() != "yes":
        break

show_totals()
save_to_csv()

print("\n PROGRAM COMPLETED ")