import pandas as pd
import psycopg2
from config import DB_CONFIG
from .base_source import DataSource

class PostgresSource(DataSource):

    def _connect(self):
        return psycopg2.connect(**DB_CONFIG)

    def get_users(self):
        conn = self._connect()
        return pd.read_sql("SELECT * FROM users", conn)

    def get_posts(self):
        conn = self._connect()
        return pd.read_sql("SELECT * FROM posts", conn)

    def get_comments(self):
        conn = self._connect()
        return pd.read_sql("SELECT * FROM comments", conn)