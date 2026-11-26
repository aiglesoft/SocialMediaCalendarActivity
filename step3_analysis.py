"""Step 3: analyze activity by weekday, by hour and by platform."""
from collections import defaultdict

from step2_load_data import load_data

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def group_average(posts, key):
    """Group by key(post) and return {group: (count, average engagement)}."""
    groups = defaultdict(list)
    for post in posts:
        groups[key(post)].append(post["engagement"])
    return {g: (len(v), sum(v) / len(v)) for g, v in groups.items()}


def by_weekday(posts):
    raw = group_average(posts, lambda p: p["date"].weekday())   # 0 = Monday
    return {DAYS[i]: raw[i] for i in sorted(raw)}


def by_hour(posts):
    raw = group_average(posts, lambda p: p["hour"])
    return {f"{h}h": raw[h] for h in sorted(raw)}


def by_platform(posts):
    return group_average(posts, lambda p: p["platform"])


def best(results):
    """Name of the group with the highest average engagement."""
    return max(results, key=lambda g: results[g][1])


def print_table(title, results):
    print(f"\n{title}")
    print(f"{'':12}{'Posts':>14}{'Avg engagement':>20}")
    for group, (count, average) in results.items():
        print(f"{group:12}{count:>14}{average:>20.1f}")


def show_analysis(posts):
    days, hours, platforms = by_weekday(posts), by_hour(posts), by_platform(posts)
    print_table("BY DAY OF THE WEEK", days)
    print_table("BY HOUR", hours)
    print_table("BY PLATFORM", platforms)
    print("\nRECOMMENDATIONS")
    print("  Best day     :", best(days))
    print("  Best hour    :", best(hours))
    print("  Best platform:", best(platforms))


if __name__ == "__main__":
    show_analysis(load_data())
