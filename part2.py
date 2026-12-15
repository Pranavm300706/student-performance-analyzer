# ---- A. Function with a default and keyword argument ----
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
    return "D"


print(calculate_grade(72))                 # uses the default pass_mark of 40
print(calculate_grade(45, pass_mark=50))   # keyword argument -> F
print(calculate_grade(marks=88))           # keyword for marks too


# ---- B. *args: any number of marks ----
def average(*marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


print(average(70, 63, 75))
print(average(70, 63, 75, 75, 79))


# ---- C. lambda with map() and filter() ----
marks = [70, 63, 75, 75, 79, 38, 52]
with_grace = list(map(lambda m: min(m + 5, 100), marks))
passed = list(filter(lambda m: m >= 40, marks))
print("With grace:", with_grace)
print("Passed only:", passed)


# ---- D. Classes: encapsulation, inheritance, polymorphism ----
class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self._marks = marks          # underscore = "private", use the methods below

    def get_marks(self):
        return list(self._marks)     # a copy, so the outside can't change it

    def average(self):
        return average(*self._marks)

    def get_remark(self):
        return "Keep working"

    def __str__(self):
        return f"{self.name} ({self.student_id}) avg={self.average():.1f}"


class TopperStudent(Student):
    def get_remark(self):            # overrides the parent method
        return "Excellent, topper!"


s1 = Student("S1017", "Divya Murugan", [70, 63, 75, 75, 79])
s2 = TopperStudent("S1368", "Praveen Krishnan", [98, 85, 94, 80, 79])

# Polymorphism: same call, different behaviour depending on the class
for s in (s1, s2):
    print(s, "->", s.get_remark())

print("Marks of s1:", s1.get_marks())