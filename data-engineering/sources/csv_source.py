import pandas as pd
from .base_source import DataSource

class CSVSource(DataSource):

    def get_users(self):
        return pd.read_csv("sample-data/users.csv")

    def get_posts(self):
        return pd.read_csv("sample-data/posts.csv")

    def get_comments(self):
        return pd.read_csv("sample-data/comments.csv")