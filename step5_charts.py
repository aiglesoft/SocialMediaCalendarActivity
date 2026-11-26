"""Step 5: draw the results (average engagement by weekday and by hour)."""
import matplotlib
matplotlib.use("Agg")                    # write to a file, no window
import matplotlib.pyplot as plt

from step2_load_data import load_data
from step3_analysis import by_weekday, by_hour, best


def draw(ax, results, title):
    names = list(results)
    averages = [results[n][1] for n in names]
    winner = best(results)
    colors = ["#0070C0" if n == winner else "#9FB6C3" for n in names]
    ax.bar(names, averages, color=colors)
    ax.set_title(title)
    ax.set_ylabel("Average engagement")
    ax.tick_params(axis="x", rotation=45)


def create_chart(posts, filename="chart.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    draw(ax1, by_weekday(posts), "By day of the week")
    draw(ax2, by_hour(posts), "By posting hour")
    fig.tight_layout()
    fig.savefig(filename, dpi=120)
    print("Chart saved:", filename)


if __name__ == "__main__":
    create_chart(load_data())
