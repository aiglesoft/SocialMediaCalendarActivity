"""Step 6: main program - Social Media Activity Calendar Analyzer."""
import os

from step2_load_data import load_data
from step3_analysis import show_analysis
from step4_calendar_view import show_month
from step5_charts import create_chart

MENU = """
=== SOCIAL MEDIA ACTIVITY CALENDAR ANALYZER ===
1. Activity analysis (days, hours, platforms)
2. Monthly calendar
3. Create the chart
0. Quit
"""


def ask_month():
    try:
        entry = input("Month and year (e.g. 10 2026): ").split()
        return int(entry[1]), int(entry[0])            # year, month
    except (ValueError, IndexError):
        print("Invalid format, example: 10 2026")
        return None


def main():
    if not os.path.exists("activity.csv"):
        print("activity.csv not found: run step1_generate_data.py first")
        return
    posts = load_data()
    while True:
        print(MENU)
        choice = input("Your choice: ").strip()
        if choice == "1":
            show_analysis(posts)
        elif choice == "2":
            chosen = ask_month()
            if chosen and 1 <= chosen[1] <= 12:
                show_month(posts, *chosen)
        elif choice == "3":
            create_chart(posts)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
