import pandas as pd
import json


def load_data():
    df = pd.read_csv(
        "student_performance.csv",
        keep_default_na=False,
        na_values=[""],
    )
    dept = pd.read_csv("department_info.csv")
    return df, dept


def missing_report(df):
    """Count of missing values per column (only columns that have any)."""
    m = df.isna().sum()
    return m[m > 0]


def iqr_bounds(series):
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def clean_data(df):
    # 1. duplicates
    df = df.drop_duplicates().reset_index(drop=True)

    # 2. gender
    df["Gender"] = df["Gender"].str.strip().str.title().fillna("Unknown")

    # 3. missing values
    df["Parental_Education"] = df["Parental_Education"].fillna("Unknown")
    num_cols = ["Attendance_Pct", "Study_Hours_Per_Week",
                "Math", "Python", "Statistics", "DBMS", "English"]
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    # 4. outliers in study hours: cap at the IQR bounds
    low, high = iqr_bounds(df["Study_Hours_Per_Week"])
    low = max(low, 0)   # hours can't be negative
    df["Study_Hours_Per_Week"] = df["Study_Hours_Per_Week"].clip(low, high)

    # 5. dates
    df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y")

    return df


def save_clean_csv(df, path="cleaned_students.csv"):
    try:
        df.to_csv(path, index=False)
    except PermissionError:
        print(f"Cannot write {path}. Is it open in another program?")
    else:
        print(f"Saved {path} ({len(df)} rows)")
    finally:
        print("save_clean_csv finished")


def save_summary_json(df, path="summary.json"):
    by_dept = df.groupby("Department")["Average"].mean().round(2)
    summary = {
        "total_students": int(len(df)),
        "pass_count": int((df["Result"] == "Pass").sum()),
        "fail_count": int((df["Result"] == "Fail").sum()),
        "overall_average": round(float(df["Average"].mean()), 2),
        "best_department": str(by_dept.idxmax()),
        "department_averages": {k: float(v) for k, v in by_dept.items()},
        "grade_counts": {k: int(v) for k, v in df["Grade"].value_counts().items()},
    }
    try:
        with open(path, "w") as f:
            json.dump(summary, f, indent=4)
    except OSError as e:
        print("Could not write JSON:", e)
    else:
        print(f"Saved {path}")


def safe_load(path):
    try:
        df = pd.read_csv(path, keep_default_na=False, na_values=[""])
        df["Math"] = pd.to_numeric(df["Math"], errors="raise")
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except ValueError as e:
        print("Bad value in the data:", e)
        return None
    else:
        print(f"Loaded {len(df)} rows from {path}")
        return df
    finally:
        print("safe_load finished")