"""Step 4: display a monthly calendar with the number of posts per day."""
import calendar
from collections import Counter

from step2_load_data import load_data

MONTHS = ["", "January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def show_month(posts, year, month):
    """Each cell: day:number of posts (day:- if none)."""
    per_day = Counter(p["date"] for p in posts)
    weeks = calendar.Calendar(firstweekday=0).monthdatescalendar(year, month)
    print()
    print(f"{MONTHS[month]} {year}".center(49))
    print("".join(f"{d:^7}" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))
    empty_days = 0
    for week in weeks:
        line = ""
        for d in week:
            if d.month != month:
                line += " " * 7                   # day from another month
                continue
            n = per_day.get(d, 0)
            empty_days += (n == 0)
            line += f"{d.day:>2}:{n if n else '-':<4} "
        print(line)
    total = sum(n for d, n in per_day.items() if d.year == year and d.month == month)
    print(f"\n{total} posts, {empty_days} days without posts")


if __name__ == "__main__":
    show_month(load_data(), 2026, 10)
