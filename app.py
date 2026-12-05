
import gradio as gr
import matplotlib.pyplot as plt
from main import ExpenseTracker, CATEGORIES

tracker = ExpenseTracker()


def register(student_id, name):
    return tracker.register(student_id, name)


def add_expense(student_id, description, category, amount):
    try:
        amount = float(amount)
        return tracker.add_expense(student_id, description, category, amount)
    except (ValueError, TypeError):
        return "Enter a valid amount."


def view_expenses(student_id):
    return tracker.view_expenses(student_id)


def save_budget(student_id, amount):
    return tracker.set_budget(student_id, amount)


def save_category_budget(student_id, category, amount):
    return tracker.set_category_budget(student_id, category, amount)


def show_summary(student_id):
    return tracker.get_summary(student_id)


def show_chart(student_id):
    expenses = tracker.get_expenses(student_id)

    totals = {}

    for category in CATEGORIES:
        totals[category] = 0

    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    names = []
    amounts = []

    for category in CATEGORIES:
        if totals[category] > 0:
            names.append(category)
            amounts.append(totals[category])

    if len(amounts) == 0:
        return None

    figure, chart = plt.subplots()
    chart.pie(amounts, labels=names, autopct="%1.1f%%")
    chart.set_title("Monthly Expenses")

    return figure


with gr.Blocks() as app:

    gr.Markdown("# Student Expense Tracker")

    gr.Markdown("## Register Student")

    student_id = gr.Textbox(label="Student ID")
    name = gr.Textbox(label="Student Name")

    register_button = gr.Button("Register")
    register_output = gr.Textbox(label="Message")

    register_button.click(register, [student_id, name], register_output)

    gr.Markdown("## Add Expense")

    description = gr.Textbox(label="Description")
    category = gr.Dropdown(CATEGORIES, label="Category")
    amount = gr.Number(label="Amount in AED")

    add_button = gr.Button("Add Expense")
    add_output = gr.Textbox(label="Message")

    add_button.click(
        add_expense,
        [student_id, description, category, amount],
        add_output
    )

    gr.Markdown("## View Expenses")

    view_button = gr.Button("View Expenses")
    view_output = gr.Textbox(lines=8)

    view_button.click(view_expenses, student_id, view_output)

    gr.Markdown("## Monthly Budget")

    budget = gr.Number(label="Monthly Budget in AED")
    budget_button = gr.Button("Save Budget")
    budget_output = gr.Textbox(label="Message")

    budget_button.click(save_budget, [student_id, budget], budget_output)

    gr.Markdown("## Category Budget")

    budget_category = gr.Dropdown(CATEGORIES, label="Category")
    category_budget = gr.Number(label="Category Budget in AED")

    category_button = gr.Button("Save Category Budget")
    category_output = gr.Textbox(label="Message")

    category_button.click(
        save_category_budget,
        [student_id, budget_category, category_budget],
        category_output
    )

    gr.Markdown("## Monthly Summary")

    summary_button = gr.Button("Show Summary")
    summary_output = gr.Textbox(lines=4)

    summary_button.click(show_summary, student_id, summary_output)

    gr.Markdown("## Expense Chart")

    chart_button = gr.Button("Show Chart")
    chart_output = gr.Plot()

    chart_button.click(show_chart, student_id, chart_output)


app.launch()

