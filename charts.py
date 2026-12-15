import matplotlib.pyplot as plt
from analysis import SUBJECTS

GRADE_ORDER = ["A+", "A", "B", "C", "D", "F"]


def dashboard(df, path="dashboard.png"):
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    # 1. Bar: average by department
    dept_avg = df.groupby("Department")["Average"].mean().sort_values()
    bars = axes[0, 0].bar(dept_avg.index, dept_avg.values, color="steelblue")
    axes[0, 0].bar_label(bars, fmt="%.1f")
    axes[0, 0].set_title("Average Marks by Department")
    axes[0, 0].set_ylabel("Average")

    # 2. Histogram: distribution of Average
    axes[0, 1].hist(df["Average"], bins=20, color="seagreen", edgecolor="white")
    axes[0, 1].set_title("Distribution of Average Marks")
    axes[0, 1].set_xlabel("Average")
    axes[0, 1].set_ylabel("Students")

    # 3. Scatter: study hours vs average
    axes[0, 2].scatter(df["Study_Hours_Per_Week"], df["Average"],
                       alpha=0.5, color="darkorange")
    axes[0, 2].set_title("Study Hours vs Average")
    axes[0, 2].set_xlabel("Study hours per week")
    axes[0, 2].set_ylabel("Average")

    # 4. Box: marks by subject
    axes[1, 0].boxplot([df[s] for s in SUBJECTS])
    axes[1, 0].set_xticklabels(SUBJECTS)
    axes[1, 0].set_title("Marks by Subject")
    axes[1, 0].set_ylabel("Marks")

    # 5. Pie: grade distribution
    grades = df["Grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)
    axes[1, 1].pie(grades.values, startangle=90,
                   autopct=lambda p: f"{p:.1f}%" if p > 3 else "")
    axes[1, 1].legend(grades.index, title="Grade", loc="upper right", fontsize=9)
    axes[1, 1].set_title("Grade Distribution")

    # 6. Line: average by exam date
    by_date = df.groupby("Exam_Date")["Average"].mean().sort_index()
    axes[1, 2].plot(by_date.index, by_date.values, marker="o", color="purple")
    axes[1, 2].set_title("Average Marks by Exam Date")
    axes[1, 2].set_ylabel("Average")
    axes[1, 2].tick_params(axis="x", rotation=45)

    fig.suptitle("Student Performance Dashboard", fontsize=18)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    print(f"Saved {path}")
    plt.show()