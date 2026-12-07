import csv
import matplotlib.pyplot as plt


class Analytics:
    def __init__(self, filename):
        self.filename = filename

    def read_records(self):
        records = []
        try:
            file = open(self.filename, "r", newline="")
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
            file.close()
        except FileNotFoundError:
            print("No transaction file found.")
        return records

    def show_summary(self):
        records = self.read_records()
        total_income = 0
        total_expense = 0

        for row in records:
            amount = float(row["Amount"])
            if row["Type"] == "Income":
                total_income = total_income + amount
            else:
                total_expense = total_expense + amount

        balance = total_income - total_expense
        if total_income > 0:
            percentage = (total_expense / total_income) * 100
        else:
            percentage = 0

        print("\n========== FINANCIAL SUMMARY ==========")
        print(f"Total Pocket Money / Income: Rs. {total_income:.2f}")
        print(f"Total Student Expenses: Rs. {total_expense:.2f}")
        print(f"Remaining Balance: Rs. {balance:.2f}")
        print(f"Percentage of Income Spent: {percentage:.2f}%")

    def monthly_category_chart(self, month):
        records = self.read_records()
        category_total = {}

        for row in records:
            if row["Type"] == "Expense" and row["Date"][0:7] == month:
                category = row["Category"]
                amount = float(row["Amount"])
                if category in category_total:
                    category_total[category] = category_total[category] + amount
                else:
                    category_total[category] = amount

        if len(category_total) == 0:
            print("No expenses found for this month.")
            return

        plt.bar(category_total.keys(), category_total.values())
        plt.title("Monthly Spending by Category - " + month)
        plt.xlabel("Category")
        plt.ylabel("Amount in INR")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

    def income_expense_chart(self):
        records = self.read_records()
        monthly_income = {}
        monthly_expense = {}

        for row in records:
            month = row["Date"][0:7]
            amount = float(row["Amount"])
            if month not in monthly_income:
                monthly_income[month] = 0
                monthly_expense[month] = 0

            if row["Type"] == "Income":
                monthly_income[month] = monthly_income[month] + amount
            else:
                monthly_expense[month] = monthly_expense[month] + amount

        months = sorted(monthly_income.keys())
        if len(months) == 0:
            print("No records available.")
            return

        income_values = []
        expense_values = []
        for month in months:
            income_values.append(monthly_income[month])
            expense_values.append(monthly_expense[month])

        plt.plot(months, income_values, marker="o", label="Income")
        plt.plot(months, expense_values, marker="o", label="Expense")
        plt.title("Monthly Income vs Expense")
        plt.xlabel("Month")
        plt.ylabel("Amount in INR")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def transaction_histogram(self):
        records = self.read_records()
        amounts = []

        for row in records:
            amounts.append(float(row["Amount"]))

        if len(amounts) == 0:
            print("No transactions available.")
            return

        plt.hist(amounts, bins=8, edgecolor="black")
        plt.title("Transaction Amount Distribution")
        plt.xlabel("Transaction Amount in INR")
        plt.ylabel("Number of Transactions")
        plt.tight_layout()
        plt.show()
