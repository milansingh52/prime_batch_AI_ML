class Student:
    college_name = "ABC college"   #class 

    def __init__(self, name, gpa):
        self.name = name #instance
        self.gpa = gpa


stu1 = Student("Rahul", 9.2)

print(Student.college_name)
print(stu1.name)