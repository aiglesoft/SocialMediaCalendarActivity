"""Step 2: read activity.csv and prepare the data."""
import csv
from datetime import date


def load_data(filename="activity.csv"):
    """Return a list of posts (dictionaries with the right types)."""
    posts = []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            post = {
                "date": date.fromisoformat(row["date"]),
                "hour": int(row["hour"]),
                "platform": row["platform"],
                "likes": int(row["likes"]),
                "comments": int(row["comments"]),
                "shares": int(row["shares"]),
            }
            post["engagement"] = post["likes"] + post["comments"] + post["shares"]
            posts.append(post)
    return posts


if __name__ == "__main__":
    posts = load_data()
    print(len(posts), "posts loaded")
    print("First:", posts[0])
    print("Last :", posts[-1]["date"])
