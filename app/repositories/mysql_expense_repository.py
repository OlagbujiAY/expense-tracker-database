from app.config.database_connection import DatabaseConnection
from app.models.expense import Expense
from app.models.category import Category


class MySQLExpenseRepository:

    def __init__(self):
        self.database = DatabaseConnection()

    # Get the category name whether category is a string or Category object.
    def _get_category_name(self, expense):
        if hasattr(expense.category, "name"):
            return expense.category.name

        return expense.category

    def save_expense(self, expense):

        connection = self.database.connect()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Find the category ID.
            category_name = self._get_category_name(expense)

            cursor.execute(
                "SELECT id FROM categories WHERE name = %s",
                (category_name,)
            )

            category = cursor.fetchone()

            if category is None:
                print(f"Category '{category_name}' not found.")
                return False

            category_id = category[0]

            # Insert the expense.
            query = """
                INSERT INTO expenses
                (amount, description, expense_date, category_id)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                expense.amount,
                None,
                expense.expense_date,
                category_id
            )

            cursor.execute(query, values)
            connection.commit()

            # Store the actual MySQL ID in the expense object.
            expense.id = cursor.lastrowid

            print("Expense saved to MySQL successfully!")
            return True

        except Exception as error:
            connection.rollback()
            print(f"Error saving expense: {error}")
            return False

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def get_all_expenses(self):

        connection = self.database.connect()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    expenses.id,
                    expenses.amount,
                    expenses.description,
                    expenses.expense_date,
                    categories.name AS category,
                    categories.description AS category_description
                FROM expenses
                JOIN categories
                    ON expenses.category_id = categories.id
                ORDER BY expenses.expense_date DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Exception as error:
            print(f"Error retrieving expenses: {error}")
            return []

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # Convert MySQL records into Expense objects.
    def load_expenses(self):

        rows = self.get_all_expenses()

        expenses = []

        for row in rows:
            category = Category(
                name=row["category"],
                description=row["category_description"] or ""
            )

            expense = Expense(
                amount=row["amount"],
                category=category,
                expense_date=row["expense_date"]
            )

            # Preserve the original MySQL record ID.
            expense.id = row["id"]

            expenses.append(expense)

        return expenses
    def delete_expense(self, expense_id):

        connection = self.database.connect()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            query = "DELETE FROM expenses WHERE id = %s"

            cursor.execute(query, (expense_id,))
            connection.commit()

            return cursor.rowcount > 0

        except Exception as error:
            connection.rollback()
            print(f"Error deleting expense: {error}")
            return False

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def update_expense(self, expense_id, expense):

        connection = self.database.connect()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Get the category name.
            category_name = self._get_category_name(expense)

            # Find the category ID.
            cursor.execute(
                "SELECT id FROM categories WHERE name = %s",
                (category_name,)
            )

            category = cursor.fetchone()

            if category is None:
                print(f"Category '{category_name}' not found.")
                return False

            category_id = category[0]

            # Update the expense.
            query = """
                UPDATE expenses
                SET amount = %s,
                    description = %s,
                    expense_date = %s,
                    category_id = %s
                WHERE id = %s
            """

            values = (
                expense.amount,
                None,
                expense.expense_date,
                category_id,
                expense_id
            )

            cursor.execute(query, values)
            connection.commit()

            if cursor.rowcount > 0:
                print("Expense updated successfully!")
                return True

            print("No expense found with that ID, or no values changed.")
            return False

        except Exception as error:
            connection.rollback()
            print(f"Error updating expense: {error}")
            return False

        finally:
            if cursor:
                cursor.close()

            connection.close()
