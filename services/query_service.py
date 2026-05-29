import json
import re
import pandas as pd
from llm.gemini_handler import GeminiHandler
from database.db_manager import DatabaseManager


class QueryService:
    """
    Converts natural language questions to SQL
    and executes them on the SQLite database.
    """

    def __init__(self):
        self.llm = GeminiHandler()
        self.db = DatabaseManager()

    def _load_prompt(self) -> str:
        with open("prompts/sql_generation_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()

    def _load_optimization_prompt(self) -> str:
        with open("prompts/sql_optimization_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()

    def optimize_sql(self, sql: str) -> str:
        """Send a generated SQL query to Gemini for optimization suggestions."""
        base_prompt = self._load_optimization_prompt()
        full_prompt = f"{base_prompt}\n\nInput Query:\n{sql}\n\nOptimized Query and Recommendations:"
        return self.llm.generate(full_prompt)

    def natural_language_to_sql(self, user_question: str) -> str:
        """Ask Gemini to translate a natural language question to SQL."""
        base_prompt = self._load_prompt()
        full_prompt = f"{base_prompt}\n\nUser Question: {user_question}\nSQL Query:"
        raw = self.llm.generate(full_prompt)
        # Extract just the SQL from markdown code blocks if present
        sql = re.sub(r"```(?:sql)?", "", raw, flags=re.IGNORECASE).replace("```", "").strip()
        return sql

    def run_nl_query(self, user_question: str):
        """
        Full pipeline: NL → SQL → Execute → Return DataFrame.
        Returns (sql_query, dataframe_or_none, message).
        """
        sql = self.natural_language_to_sql(user_question)

        if not self.db.is_safe_query(sql):
            return sql, None, "Generated query is not a safe SELECT statement."

        try:
            columns, rows = self.db.execute_query(sql)
            if not rows:
                return sql, None, "No results for the query."
            df = pd.DataFrame(rows, columns=columns)
            return sql, df, "Success"
        except RuntimeError as e:
            return sql, None, str(e)
