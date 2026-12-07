# Personal Expense Tracker & Budget Advisor

## Introduction
This is a beginner-friendly Python project designed to help college students record income and expenses, manage category-wise monthly budgets and understand their spending.

## Features
- Add income and expenses
- Show all transactions
- Show monthly category budgets
- Financial summary with remaining balance and percentage of income spent
- Monthly spending bar chart
- Income vs expense line chart
- Transaction amount histogram
- Search transactions by category
- Change a category budget during the program session

## Python concepts used
- Classes and objects
- Inheritance
- Functions
- while loop and if-elif-else
- Lists and dictionaries
- CSV file handling
- try-except input validation
- Matplotlib charts

## Files
- `main.py`: Main menu and program functions
- `transaction.py`: Transaction, Expense and Income classes
- `budget.py`: Category budgets and budget alerts
- `analytics.py`: Financial summary and graphs
- `transactions.csv`: Sample student transactions
- `README.md`: Project information

## Requirements
Python 3 and Matplotlib.

Install Matplotlib:
```bash
python -m pip install matplotlib
```

## Run
Open the project folder in VS Code, open Terminal, and run:
```bash
python main.py
```

## Date formats
Transaction date: `YYYY-MM-DD`
Budget/chart month: `YYYY-MM`

## Note
Budget changes made from the menu last only for the current program session. To change default budgets permanently, edit the dictionary in `budget.py`.
