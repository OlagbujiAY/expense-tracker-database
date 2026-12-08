
import yaml
from pathlib import Path


class DatabaseConfig:

    def __init__(self):
        self.config_path = (
            Path(__file__).parent / "database.yaml"
        )

    def load_config(self):
        with open(self.config_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        return config["database"]
