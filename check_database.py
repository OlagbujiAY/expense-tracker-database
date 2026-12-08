from app.config.database_connection import DatabaseConnection

database = DatabaseConnection()
connection = database.connect()

if connection is None:
    print("Could not connect to MySQL.")
else:
    cursor = connection.cursor()

    try:
        # Show all the available tables.
        cursor.execute("SHOW TABLES")

        print("\nDATABASE TABLES:")

        for table in cursor.fetchall():
            print(table[0])

        # Show allthe structure of the categories table.
        print("\nCATEGORIES TABLE STRUCTURE:")
        cursor.execute("DESCRIBE categories")

        for column in cursor.fetchall():
            print(column)

        # Show all the structure of the expenses table.
        print("\nEXPENSES TABLE STRUCTURE:")
        cursor.execute("DESCRIBE expenses")

        for column in cursor.fetchall():
            print(column)

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()
