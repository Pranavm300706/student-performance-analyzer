
import pandas as pd
from loader import iqr_bounds

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]


def calculate_grade(marks, pass_mark=40):
    if marks < pass_mark:
        return "F"
    elif marks >= 85:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "D"


def add_columns(df, stats_low, stats_high):
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = df["Total"] / len(SUBJECTS)
    df["Grade"] = df["Average"].apply(calculate_grade)
    df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    df["Stats_Outlier"] = (df["Statistics"] < stats_low) | (df["Statistics"] > stats_high)
    return df


def top_students(df, n=10):
    return df.sort_values("Average", ascending=False).head(n)[
        ["Student_ID", "Name", "Department", "Average", "Grade"]
    ]


def group_summary(df, column):
    return df.groupby(column)["Average"].agg(["count", "mean", "max", "min"]).round(2)


def merge_departments(df, dept):
    return df.merge(dept, on="Department", how="left")


def basic_overview(df):
    print("Shape:", df.shape)
    print("\nData types:\n", df.dtypes)
    print("\nUnique counts:\n", df.nunique())


def outlier_report(df, cols):
    rows = []
    for col in cols:
        low, high = iqr_bounds(df[col])
        count = ((df[col] < low) | (df[col] > high)).sum()
        rows.append({"Column": col, "Lower": round(low, 1),
                     "Upper": round(high, 1), "Outliers": int(count)})
    return pd.DataFrame(rows)


def descriptive_stats(df, col="Average"):
    s = df[col]
    return {
        "mean": round(s.mean(), 2),
        "median": round(s.median(), 2),
        "mode": round(s.mode().iloc[0], 2),
        "variance": round(s.var(), 2),
        "std": round(s.std(), 2),
        "p25": round(s.quantile(0.25), 2),
        "p50": round(s.quantile(0.50), 2),
        "p75": round(s.quantile(0.75), 2),
        "p90": round(s.quantile(0.90), 2),
        "skewness": round(s.skew(), 3),
    }


def insights(df):
    print("\n===== INSIGHTS =====")

    bands = pd.cut(df["Attendance_Pct"], [0, 65, 75, 85, 100])
    print("\n1. Average by attendance band:")
    print(df.groupby(bands, observed=True)["Average"].mean().round(2))

    print("\n2. Department ranking:")
    print(df.groupby("Department")["Average"].mean().round(2)
          .sort_values(ascending=False))

    print("\n3. Subject averages:")
    print(df[SUBJECTS].mean().round(2).sort_values())

    print("\n4. Internet access:")
    print(df.groupby("Internet_Access")["Average"]
          .agg(["count", "mean"]).round(2))

    risk = df[(df["Average"] < 40) | (df["Attendance_Pct"] < 65)]
    print(f"\n5. At-risk students: {len(risk)} of {len(df)}")
    print(risk[["Student_ID", "Name", "Department", "Average", "Attendance_Pct"]]
          .sort_values("Average").head(10))