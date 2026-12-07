class Transaction:
    def __init__(self, date, description, amount):
        self.date = date
        self.description = description
        self.amount = float(amount)


class Expense(Transaction):
    def __init__(self, date, description, amount, category):
        Transaction.__init__(self, date, description, amount)
        self.category = category
        self.type = "Expense"

    def get_details(self):
        return [self.date, self.type, self.category,
                self.description, self.amount]


class Income(Transaction):
    def __init__(self, date, description, amount, source):
        Transaction.__init__(self, date, description, amount)
        self.source = source
        self.type = "Income"

    def get_details(self):
        return [self.date, self.type, self.source,
                self.description, self.amount]
