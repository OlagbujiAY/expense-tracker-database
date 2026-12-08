from app.config.database_connection import DatabaseConnection


def test_database_connection():
    database = DatabaseConnection()

    connection = database.connect()

    assert connection is not None, "Could not connect to MySQL database."

    try:
        assert connection.is_connected()
    finally:
        connection.close()

    assert not connection.is_connected()
