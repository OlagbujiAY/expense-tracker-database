
from app.repositories.file_repository import FileRepository
from app.repositories.mysql_expense_repository import MySQLExpenseRepository


class StorageManager:

    def __init__(self, storage_type="file"):

        self.storage_type = storage_type.lower()

        self.file_repository = None
        self.database_repository = None

        if self.storage_type == "file":
            self.file_repository = FileRepository()

        elif self.storage_type == "database":
            self.database_repository = MySQLExpenseRepository()

        elif self.storage_type == "both":
            self.file_repository = FileRepository()
            self.database_repository = MySQLExpenseRepository()

        else:
            raise ValueError(
                f"Unsupported storage type: {storage_type}"
            )

    def load_expenses(self):

        if self.storage_type == "file":
            return self.file_repository.load_expenses()

        if self.storage_type == "database":
            return self.database_repository.load_expenses()

        # In both mode, MySQL is the primary source.
        expenses = self.database_repository.load_expenses()

        # If MySQL is empty, recover expenses from the JSON file.
        if not expenses:
            expenses = self.file_repository.load_expenses()

        return expenses

    def save_expenses(self, expenses):

        if self.storage_type == "file":
            self.file_repository.save_expenses(expenses)
            return

        # Save only expenses that do not already have a MySQL ID.
        for expense in expenses:

            if getattr(expense, "id", None) is None:

                self.database_repository.save_expense(expense)

        # In both mode, keep the JSON file as a backup.
        if self.storage_type == "both":
            self.file_repository.save_expenses(expenses)
