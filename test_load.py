from loader import safe_load

safe_load("student_performance.csv")   # works
safe_load("wrong_name.csv")            # missing file