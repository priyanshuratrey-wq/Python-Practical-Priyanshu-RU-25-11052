# Unit: 5 | Question: 5.2
# Student performance report with bar, pie and histogram charts

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": [f"Student_{i:02d}" for i in range(1, 21)],
    "Python": [78, 85, 92, 67, 74, 88, 59, 81, 90, 72, 69, 95, 83, 76, 61, 87, 79, 91, 65, 84],
    "DBMS":   [80, 79, 94, 70, 72, 86, 63, 84, 89, 75, 71, 93, 85, 78, 60, 89, 77, 90, 68, 82],
    "Maths":  [75, 82, 90, 65, 70, 84, 58, 80, 88, 73, 66, 96, 81, 74, 62, 85, 78, 92, 64, 86],
    "English":[82, 88, 91, 72, 76, 90, 65, 83, 87, 78, 70, 94, 86, 80, 67, 89, 81, 93, 69, 85],
    "Science":[79, 84, 93, 68, 73, 87, 61, 82, 91, 74, 68, 95, 84, 77, 63, 88, 80, 90, 66, 83]
}

df = pd.DataFrame(data)
subjects = ["Python", "DBMS", "Maths", "English", "Science"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\\nSubject averages:")
print(df[subjects].mean().round(2))
print("\\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

# Chart 1: subject average bar chart
averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.set_title("Average Marks by Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.legend()
for bar, value in zip(bars, averages):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f"{value:.1f}", ha="center")
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: grade distribution pie chart
grade_counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.08 if count == grade_counts.max() else 0 for count in grade_counts]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode)
ax.set_title("Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: percentage histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=7, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\\nSaved: subject_average_bar.png, grade_distribution_pie.png,")
print("percentage_histogram.png and student_performance.csv")
