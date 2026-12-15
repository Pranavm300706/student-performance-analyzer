import csv

# ---- A. Five sample records: a list of dictionaries ----
students = [
    {"id": "S1017", "name": "  divya murugan ", "dept": "CS",  "marks": [70, 63, 75, 75, 79]},
    {"id": "S1081", "name": "MEENA NATHAN",     "dept": "ECE", "marks": [63, 55, 52, 54, 75]},
    {"id": "S1186", "name": "rahul selvam",     "dept": "CS",  "marks": [66, 72, 48, 58, 81]},
    {"id": "S1328", "name": "Suresh Pillai",    "dept": "IT",  "marks": [67, 44, 43, 55, 63]},
    {"id": "S1420", "name": "kavya raman",      "dept": "IT",  "marks": [40, 45, 41, 47, 47]},
]

# ---- B. Tuple (cannot be changed) and set (no duplicates) ----
subjects = ("Math", "Python", "Statistics", "DBMS", "English")
departments = set()
for s in students:
    departments.add(s["dept"])
print("Subjects tuple:", subjects)
print("Departments set:", departments)

# ---- C. String methods on names ----
print("\nName cleaning:")
for s in students:
    clean = s["name"].strip().title()      # remove spaces, Capitalise Each Word
    parts = clean.split()                   # "Divya Murugan" -> ["Divya", "Murugan"]
    print(clean, "| first name:", parts[0], "| first 3 letters:", clean[:3])

# ---- D. Comprehensions ----
marks_above_75 = [m for s in students for m in s["marks"] if m > 75]
unique_depts = {s["dept"] for s in students}
totals = {s["id"]: sum(s["marks"]) for s in students}
print("\nMarks above 75:", marks_above_75)
print("Unique departments:", unique_depts)
print("Totals by ID:", totals)


# ---- E. Menu-driven program on the real cleaned data ----
def load_students(path="cleaned_students.csv"):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["Average"] = float(r["Average"])
    return rows


def menu():
    rows = load_students()
    while True:
        print("\n===== STUDENT MENU =====")
        print("1. Look up a student by ID")
        print("2. Show toppers")
        print("3. Count students by department")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            sid = input("Enter Student ID: ").strip().upper()
            found = [r for r in rows if r["Student_ID"] == sid]
            if found:
                r = found[0]
                print(r["Name"], "|", r["Department"], "| Average:", r["Average"],
                      "| Grade:", r["Grade"])
            else:
                print("No student with that ID.")
        elif choice == "2":
            n_text = input("How many toppers? ").strip()
            if not n_text.isdigit():
                print("Please type a number.")
                continue                      # go back to the top of the loop
            top = sorted(rows, key=lambda r: r["Average"], reverse=True)[:int(n_text)]
            for r in top:
                print(r["Student_ID"], r["Name"], r["Average"])
        elif choice == "3":
            counts = {}
            for r in rows:
                counts[r["Department"]] = counts.get(r["Department"], 0) + 1
            for dept, count in counts.items():
                print(dept, ":", count)
        elif choice == "4":
            print("Goodbye!")
            break                             # leave the while loop
        else:
            print("Invalid choice, try again.")


menu()