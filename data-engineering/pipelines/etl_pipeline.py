from ingestion.extract import extract_data
from sources.csv_source import CSVSource
from transformations.clean_posts import clean_posts
from transformations.clean_comments import clean_comments
from analytics.posts_per_category import posts_per_category


def run_pipeline():

    print("Starting ETL pipeline")

    source = CSVSource()

    users, posts, comments = extract_data(source)

    posts = clean_posts(posts)
    comments = clean_comments(comments)

    category_metrics = posts_per_category(posts)

    print("Pipeline completed")

    return category_metrics