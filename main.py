import csv
import os
from datetime import datetime
from transaction import Expense, Income
from budget import Budget
from analytics import Analytics


FILENAME = "transactions.csv"
HEADERS = ["Date", "Type", "Category", "Description", "Amount"]
INCOME_CATEGORIES = ["Pocket Money", "Scholarship", "Part-time Work",
                     "Gifts", "Other Income"]
EXPENSE_CATEGORIES = ["Food", "Transport", "Stationery",
                      "Mobile Recharge", "College Supplies", "Entertainment"]


def create_file():
    if not os.path.exists(FILENAME):
        file = open(FILENAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        file.close()


def save_transaction(details):
    file = open(FILENAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow(details)
    file.close()
    print("Transaction saved successfully.")


def get_date():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return date
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return ""


def get_category_spending(category, month):
    total = 0
    file = open(FILENAME, "r", newline="")
    reader = csv.DictReader(file)
    for row in reader:
        if (row["Type"] == "Expense" and row["Category"] == category
                and row["Date"][0:7] == month):
            total = total + float(row["Amount"])
    file.close()
    return total


def add_income():
    date = get_date()
    if date == "":
        return

    print("\nIncome Categories:", INCOME_CATEGORIES)
    source = input("Enter income category: ").title()
    if source not in INCOME_CATEGORIES:
        print("Invalid income category.")
        return

    description = input("Enter description: ")
    try:
        amount = float(input("Enter income amount: Rs. "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    income = Income(date, description, amount, source)
    save_transaction(income.get_details())


def add_expense(budget):
    date = get_date()
    if date == "":
        return

    print("\nExpense Categories:", EXPENSE_CATEGORIES)
    category = input("Enter expense category: ").title()
    if category not in EXPENSE_CATEGORIES:
        print("Invalid expense category.")
        return

    description = input("Enter description: ")
    try:
        amount = float(input("Enter expense amount: Rs. "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    expense = Expense(date, description, amount, category)
    save_transaction(expense.get_details())

    month = date[0:7]
    spent = get_category_spending(category, month)
    print("\nBudget for", category, "in", month)
    budget.check_budget(category, spent)


def show_transactions():
    file = open(FILENAME, "r", newline="")
    reader = csv.reader(file)
    print("\nDATE | TYPE | CATEGORY/SOURCE | DESCRIPTION | AMOUNT")
    for row in reader:
        print(" | ".join(row))
    file.close()


def search_transactions():
    category = input("Enter category to search: ").strip().lower()
    file = open(FILENAME, "r", newline="")
    reader = csv.DictReader(file)
    found = False

    print("\nSEARCH RESULTS")
    for row in reader:
        if row["Category"].lower() == category:
            print(" | ".join([row["Date"], row["Type"], row["Category"],
                              row["Description"], row["Amount"]]))
            found = True
    file.close()

    if not found:
        print("No transactions found for this category.")


def change_budget(budget):
    print("\nExpense Categories:", EXPENSE_CATEGORIES)
    category = input("Enter category: ").title()
    if category not in EXPENSE_CATEGORIES:
        print("Invalid category.")
        return

    try:
        amount = float(input("Enter new monthly budget: Rs. "))
        if amount <= 0:
            print("Budget must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    budget.change_budget(category, amount)


def main():
    create_file()
    budget = Budget()
    analytics = Analytics(FILENAME)

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER & BUDGET ADVISOR ==========")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show All Transactions")
        print("4. Show Category Budgets")
        print("5. Financial Summary")
        print("6. Monthly Spending by Category Bar Chart")
        print("7. Income vs Expense Line Chart")
        print("8. Transaction Amount Histogram")
        print("9. Search Transactions by Category")
        print("10. Change Category Budget")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense(budget)
        elif choice == "3":
            show_transactions()
        elif choice == "4":
            month = input("Enter month (YYYY-MM): ")
            try:
                datetime.strptime(month, "%Y-%m")
                budget.show_budgets(month, FILENAME)
            except ValueError:
                print("Invalid month. Please use YYYY-MM.")
        elif choice == "5":
            analytics.show_summary()
        elif choice == "6":
            month = input("Enter month (YYYY-MM): ")
            analytics.monthly_category_chart(month)
        elif choice == "7":
            analytics.income_expense_chart()
        elif choice == "8":
            analytics.transaction_histogram()
        elif choice == "9":
            search_transactions()
        elif choice == "10":
            change_budget(budget)
        elif choice == "11":
            print("Thank you for using Personal Expense Tracker & Budget Advisor.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
