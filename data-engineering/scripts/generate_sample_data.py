from faker import Faker
import pandas as pd
import random

fake = Faker()

categories = ["NEWS","EVENT","DISCUSSION","ALERT"]

posts = []

for i in range(50):
    posts.append({
        "id": i,
        "user_id": random.randint(1,10),
        "title": fake.sentence(),
        "content": fake.text(),
        "category": random.choice(categories),
        "created_at": fake.date_time()
    })
df = pd.DataFrame(posts)
df.to_csv("sample_data/posts.csv", index=False)