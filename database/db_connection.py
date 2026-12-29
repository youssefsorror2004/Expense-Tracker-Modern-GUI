import json
import os
import sys
import mysql.connector
from mysql.connector import Error


def get_app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._connection = None
            cls._instance._config = cls._load_config()
        return cls._instance

    @staticmethod
    def _load_config():
        default_config = {
            "host": os.environ.get("DB_HOST", "localhost"),
            "user": os.environ.get("DB_USER", ""), #<----------------------User Name
            "password": os.environ.get("DB_PASSWORD", ""), #<------------------user Password
            "database": os.environ.get("DB_NAME", "expense_tracker_db"),
            "port": int(os.environ.get("DB_PORT", "3306")),
        }
        config_path = os.path.join(get_app_dir(), "db_config.json")
        if os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                default_config.update(saved)
                default_config["port"] = int(default_config["port"])
            except Exception:
                pass
        else:
            try:
                with open(config_path, "w", encoding="utf-8") as f:
                    json.dump(default_config, f, indent=4)
            except Exception:
                pass
        return default_config

    def configure(self, host=None, user=None, password=None, database=None, port=None):
        if host is not None:
            self._config["host"] = host
        if user is not None:
            self._config["user"] = user
        if password is not None:
            self._config["password"] = password
        if database is not None:
            self._config["database"] = database
        if port is not None:
            self._config["port"] = int(port)

    def get_connection(self):
        try:
            if self._connection is None or not self._connection.is_connected():
                self._connection = mysql.connector.connect(**self._config)
            return self._connection
        except Error as exc:
            raise ConnectionError(
                f"Could not connect to MySQL database '{self._config['database']}': {exc}"
            ) from exc

    def close(self):
        if self._connection is not None and self._connection.is_connected():
            self._connection.close()
            self._connection = None