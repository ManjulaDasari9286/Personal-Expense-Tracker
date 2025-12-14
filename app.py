# ================= IMPORT REQUIRED MODULES =================

# Flask is used to create the backend web application
from flask import Flask, request, jsonify, render_template

# json module is used for file handling (save & load data)
import json

# datetime is used to store the current date of expense
from datetime import datetime


# ================= CREATE FLASK APP =================

app = Flask(__name__)

# File name where expenses will be saved
FILE_NAME = "expenses.json"


# ================= FUNCTION TO LOAD EXPENSES =================
def load_expenses():
    """
    This function reads expense data from expenses.json file.
    If file is empty or not found, it returns an empty list.
    """
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        # If file does not exist or is empty
        return []


# ================= FUNCTION TO SAVE EXPENSES =================
def save_expenses(expenses):
    """
    This function writes expense data into expenses.json file.
    """
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# ================= HOME PAGE ROUTE =================
@app.route("/")
def home():
    """
    This route loads the frontend page (index.html)
    """
    return render_template("index.html")


# ================= ADD EXPENSE ROUTE =================
@app.route("/add-expense", methods=["POST"])
def add_expense():
    """
    This route receives expense data from frontend
    and saves it into JSON file.
    """

    # Get JSON data sent from JavaScript
    data = request.json

    # Create a dictionary for one expense
    expense = {
        "amount": data["amount"],                 # Expense amount
        "category": data["category"],             # Expense category
        "date": datetime.now().strftime("%Y-%m-%d")  # Current date
    }

    # Load existing expenses
    expenses = load_expenses()

    # Add new expense to list
    expenses.append(expense)

    # Save updated expense list
    save_expenses(expenses)

    # Send success message back to frontend
    return jsonify({"message": "Expense added successfully"})


# ================= VIEW ALL EXPENSES ROUTE =================
@app.route("/expenses")
def get_expenses():
    """
    This route sends all expenses to frontend in JSON format.
    """
    return jsonify(load_expenses())


# ================= SUMMARY ROUTE =================
@app.route("/summary")
def summary():
    """
    This route calculates:
    - Total spent amount
    - Category-wise expenses
    """

    expenses = load_expenses()

    total_spent = 0
    category_summary = {}

    # Loop through all expenses
    for e in expenses:
        total_spent += e["amount"]

        if e["category"] in category_summary:
            category_summary[e["category"]] += e["amount"]
        else:
            category_summary[e["category"]] = e["amount"]

    # Return summary data
    return jsonify({
        "total_spent": total_spent,
        "category_summary": category_summary
    })


# ================= RUN FLASK APP =================
if __name__ == "__main__":
    # debug=True helps to show errors clearly during development
    app.run(debug=True)
