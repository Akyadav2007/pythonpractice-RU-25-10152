# Name: Your Name | Roll No: 001 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
names = [f"Student_{i:02d}" for i in range(1, 21)]          # 20 students

marks = pd.DataFrame(
    np.random.randint(35, 101, size=(20, 5)),
    index=names, columns=subjects
)
marks["Total"] = marks[subjects].sum(axis=1)
marks["Percentage"] = marks["Total"] / (len(subjects) * 100) * 100


def grade(pct):
    if pct >= 90: return "A"
    if pct >= 75: return "B"
    if pct >= 60: return "C"
    if pct >= 40: return "D"
    return "F"


marks["Grade"] = marks["Percentage"].apply(grade)
subject_avg = marks[subjects].mean()

print(marks.head())
print("\nSubject averages:\n", subject_avg.round(2))
print("\nGrade distribution:\n", marks["Grade"].value_counts().sort_index())

# ---------- (a) Bar chart with value labels ----------
fig, ax = plt.subplots(figsize=(9, 6))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(subjects, subject_avg, color=colors, edgecolor="black")
for bar in bars:
    ax.annotate(f"{bar.get_height():.1f}",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                ha="center", va="bottom", fontsize=10, fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(bars, subjects, title="Subjects", loc="upper right")
plt.tight_layout()
plt.savefig("bar_chart_subject_avg.png", dpi=300)
plt.close()

# ---------- (b) Pie chart with exploded top slice ----------
grade_counts = marks["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).fillna(0)
grade_counts = grade_counts[grade_counts > 0]
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts]

fig, ax = plt.subplots(figsize=(8, 8))
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90, shadow=True,
       colors=["#2ca02c", "#1f77b4", "#ff7f0e", "#9467bd", "#d62728"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(grade_counts.index, title="Grades", loc="best")
plt.tight_layout()
plt.savefig("pie_chart_grades.png", dpi=300)
plt.close()

# ---------- (c) Histogram of overall percentages ----------
fig, ax = plt.subplots(figsize=(9, 6))
ax.hist(marks["Percentage"], bins=10, color="#4C72B0", edgecolor="black", label="Students")
ax.axvline(marks["Percentage"].mean(), color="red", linestyle="--", label="Mean")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage (%)")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle=":", alpha=0.7)
ax.legend()
plt.tight_layout()
plt.savefig("histogram_percentages.png", dpi=300)
plt.close()

print("\nSaved: bar_chart_subject_avg.png, pie_chart_grades.png, histogram_percentages.png")