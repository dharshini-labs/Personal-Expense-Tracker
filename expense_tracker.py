import csv
import os
from datetime import datetime
from collections import defaultdict

# CSV file to store expenses
FILE_NAME = "expenses.csv"

# CSV column names
FIELDNAMES = ["Date", "Category", "Amount", "Description"]


# ==================== CSV FILE SETUP ====================

def initialize_file():
    """Create the CSV file if it does not exist."""

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

            writer.writeheader()


# ==================== INPUT VALIDATION ====================

def get_amount():

    while True:

        try:
            amount = float(input("Enter expense amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("Invalid input! Please enter a valid amount.")


def get_date():

    while True:

        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")

        if date == "":
            return datetime.today().strftime("%Y-%m-%d")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")


# ==================== ADD EXPENSE ====================

def add_expense():

    print("\n========== ADD EXPENSE ==========")

    date = get_date()

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty.")
        return

    amount = get_amount()

    description = input("Enter description: ").strip()

    expense = {
        "Date": date,
        "Category": category,
        "Amount": f"{amount:.2f}",
        "Description": description
    }

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)

        writer.writerow(expense)

    print("\nExpense added successfully!")


# ==================== READ EXPENSES ====================

def read_expenses():

    expenses = []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses


# ==================== VIEW EXPENSES ====================

def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0

    print("-" * 75)

    print(
        f"{'Date':<12}"
        f"{'Category':<18}"
        f"{'Amount':<15}"
        f"Description"
    )

    print("-" * 75)

    for expense in expenses:

        amount = float(expense["Amount"])

        total += amount

        print(
            f"{expense['Date']:<12}"
            f"{expense['Category']:<18}"
            f"₹{amount:<14.2f}"
            f"{expense['Description']}"
        )

    print("-" * 75)

    print(f"Total Expenses: ₹{total:.2f}")


# ==================== FILTER EXPENSES ====================

def filter_expenses():

    print("\n========== FILTER EXPENSES ==========")

    category = input("Enter category to filter: ").strip().lower()

    expenses = read_expenses()

    filtered_expenses = [
        expense for expense in expenses
        if expense["Category"].lower() == category
    ]

    if not filtered_expenses:
        print("No expenses found for this category.")
        return

    total = 0

    print(f"\nExpenses in category: {category.title()}")

    for expense in filtered_expenses:

        amount = float(expense["Amount"])

        total += amount

        print(
            f"{expense['Date']} | "
            f"{expense['Category']} | "
            f"₹{amount:.2f} | "
            f"{expense['Description']}"
        )

    print(f"\nTotal for {category.title()}: ₹{total:.2f}")


# ==================== CATEGORY STATISTICS ====================

def category_summary():

    print("\n========== CATEGORY SUMMARY ==========")

    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = defaultdict(float)

    for expense in expenses:

        category = expense["Category"]

        amount = float(expense["Amount"])

        category_totals[category] += amount

    grand_total = sum(category_totals.values())

    for category, total in sorted(category_totals.items()):

        print(f"{category}: ₹{total:.2f}")

    print("-" * 35)

    print(f"Total Spending: ₹{grand_total:.2f}")


# ==================== MAIN MENU ====================

def main():

    initialize_file()

    print("\n===================================")
    print("     PERSONAL EXPENSE TRACKER")
    print("===================================")

    while True:

        print("\n------------- MAIN MENU -------------")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses by Category")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            filter_expenses()

        elif choice == "4":

            category_summary()

        elif choice == "5":

            print("\nThank you for using Personal Expense Tracker!")

            break

        else:

            print("Invalid choice! Please select 1-5.")


# ==================== PROGRAM EXECUTION ====================

if __name__ == "__main__":

    main()