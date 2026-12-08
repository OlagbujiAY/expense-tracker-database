import yaml

from app.config.database_config import DatabaseConfig


def test_load_database_configuration(tmp_path):
    # Create a temporary YAML configuration
    config_data = {
        "database": {
            "host": "localhost",
            "port": 3306,
            "user": "test_user",
            "password": "test_password",
            "database": "test_expense_tracker"
        }
    }

    config_file = tmp_path / "database.yaml"

    with open(config_file, "w", encoding="utf-8") as file:
        yaml.safe_dump(config_data, file)

    # Point DatabaseConfig to the temporary YAML file
    config = DatabaseConfig()
    config.config_path = config_file

    database_settings = config.load_config()

    assert database_settings["host"] == "localhost"
    assert database_settings["port"] == 3306
    assert database_settings["user"] == "test_user"
    assert database_settings["password"] == "test_password"
    assert database_settings["database"] == "test_expense_tracker"


def test_database_configuration_returns_dictionary(tmp_path):
    config_data = {
        "database": {
            "host": "localhost",
            "port": 3306,
            "user": "test_user",
            "password": "test_password",
            "database": "test_expense_tracker"
        }
    }

    config_file = tmp_path / "database.yaml"

    with open(config_file, "w", encoding="utf-8") as file:
        yaml.safe_dump(config_data, file)

    config = DatabaseConfig()
    config.config_path = config_file

    database_settings = config.load_config()

    assert isinstance(database_settings, dict)
