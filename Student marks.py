
# main.py

marks = {
    "Sahil": 23,
    "Saroj": 35,
    "Farah": 77,
    "Jay": 100
}

print("Student Result")

for student, mark in marks.items():
    if mark <= 33:
        print(student, "=", mark, "- Fail")
    else:
        print(student, "=", mark, "- Pass")
