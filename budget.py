import csv

class Budget:
    def __init__(self):
        self.category_budgets = {
            "Food": 2500,
            "Transport": 2200,
            "Stationery": 500,
            "Mobile Recharge": 300,
            "College Supplies": 700,
            "Entertainment": 600
        }

    def show_budgets(self, month, filename):
        spent = {}
        for category in self.category_budgets:
            spent[category] = 0

        file = open(filename, "r", newline="")
        reader = csv.DictReader(file)
        for row in reader:
            if row["Type"] == "Expense" and row["Date"][0:7] == month:
                category = row["Category"]
                if category in spent:
                    spent[category] = spent[category] + float(row["Amount"])
        file.close()

        print("\nCATEGORY BUDGETS FOR", month)
        for category in self.category_budgets:
            limit = self.category_budgets[category]
            print("\n", category, "Budget:", limit)
            print("Spent:", spent[category])
            if spent[category] > limit:
                print("WARNING: Budget limit crossed!")
            elif spent[category] == limit:
                print("Alert: Budget limit reached.")
            else:
                print("Remaining:", limit - spent[category])

    def check_budget(self, category, spent):
        limit = self.category_budgets[category]
        if spent > limit:
            print("WARNING: Budget limit crossed!")
            print("Extra spending:", spent - limit)
        elif spent == limit:
            print("Alert: You have reached your budget limit.")
        else:
            print("Remaining budget:", limit - spent)

    def change_budget(self, category, amount):
        self.category_budgets[category] = amount
        print("Budget changed successfully.")
