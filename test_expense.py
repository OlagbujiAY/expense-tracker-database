
from app.models.expense import Expense
from app.models.category import Category

# Create a category
food = Category("Food", "Expenses related to meals")

# Create an expense belonging to that category
expense1 = Expense(5000, food, "2026-12-07")

# Display the expense
print("Expense:", expense1)
print("Amount:", expense1.amount)
print("Category:", expense1.category.name)
print("Category description:", expense1.category.description)
print("Date:", expense1.expense_date)
