import sqlite3
import os
from pathlib import Path


class DatabaseManager:
    """Handles all SQLite database operations."""

    # Only SELECT statements are allowed for safety
    ALLOWED_STATEMENT = "SELECT"

    def __init__(self, db_path: str = "data/sales.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    def get_connection(self):
        """Return a new SQLite connection."""
        return sqlite3.connect(self.db_path)

    def initialize(self):
        """
        Auto-initialize the database on first run:
        1. Create tables from schema.sql
        2. Seed data from seed_data.sql
        Safe to call on every app startup — uses INSERT OR IGNORE.
        """
        for sql_file in ["schema.sql", "seed_data.sql"]:
            file_path = Path(__file__).parent / sql_file
            with open(file_path, "r") as f:
                sql = f.read()
            conn = self.get_connection()
            try:
                conn.executescript(sql)
                conn.commit()
            finally:
                conn.close()

    def is_safe_query(self, query: str) -> bool:
        """Validate that the query is a SELECT-only statement."""
        cleaned = query.strip().upper()
        # Block dangerous keywords
        dangerous = ["DROP", "DELETE", "INSERT", "UPDATE", "ALTER", "CREATE", "TRUNCATE"]
        if not cleaned.startswith(self.ALLOWED_STATEMENT):
            return False
        for word in dangerous:
            if word in cleaned:
                return False
        return True

    def execute_query(self, query: str):
        """
        Execute a validated SELECT query and return results.
        Returns (columns, rows) or raises ValueError for unsafe queries.
        """
        if not self.is_safe_query(query):
            raise ValueError("Only SELECT queries are allowed.")

        conn = self.get_connection()
        try:
            cursor = conn.execute(query)
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            return columns, rows
        except sqlite3.Error as e:
            raise RuntimeError(f"SQL execution error: {e}")
        finally:
            conn.close()

    def execute_script(self, sql: str):
        """Execute a multi-statement SQL script (for data population)."""
        conn = self.get_connection()
        try:
            conn.executescript(sql)
            conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Script execution error: {e}")
        finally:
            conn.close()
