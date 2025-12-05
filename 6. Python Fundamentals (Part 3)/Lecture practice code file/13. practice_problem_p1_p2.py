info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice", "Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),
]

courses_set = set()
english_student = []

for name, course in info:
    courses_set.add(name)

    if (course == "English"):
        english_student.append(name)

    
print(courses_set)
print(english_student)
