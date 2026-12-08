
import mysql.connector
from mysql.connector import Error

from app.config.database_config import DatabaseConfig


class DatabaseConnection:

    def __init__(self):
        self.config = DatabaseConfig()

    def connect(self):

        try:
            database_settings = self.config.load_config()

            connection = mysql.connector.connect(
                host=database_settings["host"],
                port=database_settings["port"],
                user=database_settings["user"],
                password=database_settings["password"],
                database=database_settings["database"]
            )

            if connection.is_connected():
                print("Successfully connected to MySQL!")
                return connection

        except Error as error:
            print(f"MySQL connection error: {error}")

        return None
