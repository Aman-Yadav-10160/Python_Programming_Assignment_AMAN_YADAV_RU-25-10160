# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Python", "English", "Electronics"]

rng = np.random.default_rng(7)
ability = rng.integers(35, 92, size=(24, 1))
marks = np.clip(ability + rng.integers(-10, 11, size=(24, 5)), 0, 100)

df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / len(SUBJECTS)
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 50, 65, 80, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)
averages = df[SUBJECTS].mean()
print(df.to_string(index=False))
print("\nSubject averages:\n", averages.round(2), sep="")
df.to_csv(os.path.join(FOLDER, "students.csv"), index=False)


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(os.path.join(FOLDER, filename), dpi=300)
    plt.close(fig)


# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"]
bars = ax.bar(SUBJECTS, averages, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=2)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Marks", ylim=(0, 100))
ax.grid(axis="y", alpha=0.4)
ax.set_axisbelow(True)
ax.legend()
save(fig, "bar_subject_averages.png")

# (b) Pie chart, largest slice exploded
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"])
counts = counts[counts > 0]
explode = [0.1 if grade == counts.idxmax() else 0 for grade in counts.index]
fig, ax = plt.subplots(figsize=(7, 6))
wedges, _, _ = ax.pie(counts, labels=counts.index, explode=explode,
                      autopct="%1.1f%%", startangle=90)
ax.set_title("Grade Distribution")
ax.legend(wedges, counts.index, title="Grade", loc="upper left", bbox_to_anchor=(0.95, 1))
save(fig, "pie_grades.png")

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=range(20, 101, 10), edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentage", xlabel="Percentage",
       ylabel="Number of students")
ax.grid(axis="y", alpha=0.4)
ax.set_axisbelow(True)
ax.legend()
save(fig, "histogram_percentage.png")
print("\nCharts saved.")
