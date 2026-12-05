
import json
from datetime import datetime

CATEGORIES = ["Food", "Transport", "Education", "Shopping", "Entertainment", "Other"]


class ExpenseTracker:

    def __init__(self):
        self.students = {}
        self.load_data()

    # Load data
    def load_data(self):
        try:
            file = open("expenses.json", "r")
            self.students = json.load(file)
            file.close()
        except FileNotFoundError:
            self.students = {}

    # Save data
    def save_data(self):
        file = open("expenses.json", "w")
        json.dump(self.students, file)
        file.close()

    # Register student
    def register(self, student_id, name):
        if student_id == "" or name == "":
            return "Enter all details."

        if student_id in self.students:
            return "Student already exists."

        self.students[student_id] = {
            "name": name,
            "expenses": [],
            "budget": 0,
            "category_budgets": {}
        }

        self.save_data()
        return "Registration successful."

    # Add expense
    def add_expense(self, student_id, description, category, amount):
        if student_id not in self.students:
            return "Student not found."

        if description == "" or category not in CATEGORIES:
            return "Enter valid details."

        if amount is None or amount <= 0:
            return "Enter a valid amount."

        expense = {
            "description": description,
            "category": category,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        self.students[student_id]["expenses"].append(expense)

        self.save_data()
        return "Expense added."

    # Set monthly budget
    def set_budget(self, student_id, amount):
        if student_id not in self.students:
            return "Student not found."

        if amount is None or amount <= 0:
            return "Enter a valid budget."

        self.students[student_id]["budget"] = amount

        self.save_data()
        return "Monthly budget saved."

    # Set category budget
    def set_category_budget(self, student_id, category, amount):
        if student_id not in self.students:
            return "Student not found."

        if category not in CATEGORIES or amount is None or amount <= 0:
            return "Enter valid details."

        self.students[student_id]["category_budgets"][category] = amount

        self.save_data()
        return "Category budget saved."

    # Get this month's expenses
    def get_expenses(self, student_id):
        month = datetime.now().strftime("%Y-%m")
        result = []

        for expense in self.students[student_id]["expenses"]:
            if expense["date"].startswith(month):
                result.append(expense)

        return result

    # View expenses
    def view_expenses(self, student_id):
        if student_id not in self.students:
            return "Student not found."

        expenses = self.get_expenses(student_id)

        if len(expenses) == 0:
            return "No expenses this month."

        result = ""

        for expense in expenses:
            result = result + expense["description"] + "\n"
            result = result + expense["category"] + "\n"
            result = result + "AED " + str(expense["amount"]) + "\n"
            result = result + expense["date"] + "\n\n"

        return result

    # Calculate total spending
    def get_total(self, student_id):
        total = 0
        expenses = self.get_expenses(student_id)

        for expense in expenses:
            total = total + expense["amount"]

        return total

    # Monthly summary
    def get_summary(self, student_id):
        if student_id not in self.students:
            return "Student not found."

        total = self.get_total(student_id)
        budget = self.students[student_id]["budget"]
        remaining = budget - total

        result = "Monthly Budget: AED " + str(budget) + "\n"
        result = result + "Total Spent: AED " + str(total) + "\n"
        result = result + "Remaining: AED " + str(remaining)

        return result

