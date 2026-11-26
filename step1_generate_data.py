"""Step 1: create a CSV file of fictitious social media activity."""
import csv
import random
from datetime import date, timedelta

random.seed(1)                                   # same data on every run
PLATFORMS = ["Instagram", "Facebook", "LinkedIn", "YouTube"]
HOURS = [8, 12, 18, 20, 22]

start = date(2026, 10, 1)
rows = []
for day_number in range(60):                     # 60 days of activity
    day = start + timedelta(days=day_number)
    for _ in range(random.randint(0, 3)):        # 0 to 3 posts per day
        hour = random.choice(HOURS)
        likes = random.randint(5, 200)
        if hour in (18, 20):                     # small evening bonus
            likes += 100
        rows.append({
            "date": day.isoformat(),             # YYYY-MM-DD format
            "hour": hour,
            "platform": random.choice(PLATFORMS),
            "likes": likes,
            "comments": random.randint(0, 50),
            "shares": random.randint(0, 40),
        })

with open("activity.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(len(rows), "posts written to activity.csv")
