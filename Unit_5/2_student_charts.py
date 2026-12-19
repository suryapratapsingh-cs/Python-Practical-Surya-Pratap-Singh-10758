# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 5
# Question No: 5.2
# Title: Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                    # save charts to files (no window needed)
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- 1. DataFrame of 24 students ----------
np.random.seed(42)
df = pd.DataFrame(np.random.randint(35, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 80:
        return "A"
    if p >= 70:
        return "B"
    if p >= 60:
        return "C"
    if p >= 50:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "student_report.csv"), index=False)

averages = df[subjects].mean().round(2)
print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", averages.to_string())
print("\nGrade distribution:\n", df["Grade"].value_counts().to_string())

# ---------- (a) Bar chart ----------
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
bars = ax.bar(subjects, averages.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# ---------- (b) Pie chart ----------
order = ["A", "B", "C", "D", "F"]
counts = df["Grade"].value_counts().reindex(order).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]      # explode top slice
fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(counts.values, labels=counts.index, explode=explode, autopct="%1.1f%%",
                                  startangle=90, shadow=True,
                                  colors=["#4caf50", "#8bc34a", "#ffc107", "#ff9800", "#f44336"][:len(counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g} ({int(c)})" for g, c in counts.items()], title="Grades", loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# ---------- (c) Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#3f51b5", edgecolor="white", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("\nCharts saved: bar_chart.png, pie_chart.png, histogram.png")
