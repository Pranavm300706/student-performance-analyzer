from loader import (load_data, clean_data, iqr_bounds,
                    save_clean_csv, save_summary_json)
from analysis import (add_columns, top_students, group_summary,
                      merge_departments, basic_overview,
                      outlier_report, descriptive_stats, insights)
from charts import dashboard

df, dept = load_data()
df = clean_data(df)
low, high = iqr_bounds(df["Statistics"])
df = add_columns(df, low, high)
df = merge_departments(df, dept)

print("Top 10 students:\n", top_students(df))

print("\n===== EDA =====")
basic_overview(df)

cols = ["Attendance_Pct", "Study_Hours_Per_Week", "Math", "Python",
        "Statistics", "DBMS", "English", "Average"]
print("\nOutliers (IQR rule):\n", outlier_report(df, cols))

print("\nStatistics of Average:")
for name, value in descriptive_stats(df).items():
    print(f"  {name}: {value}")

corr_cols = ["Study_Hours_Per_Week", "Attendance_Pct", "Average"]
print("\nCorrelation:\n", df[corr_cols].corr().round(3))
print("\nCovariance:\n", df[corr_cols].cov().round(2))

save_clean_csv(df)
save_summary_json(df)
insights(df)
dashboard(df)