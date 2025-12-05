class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

    def get_name(self):
        return self.name
    
    def get_cgpa(self):
        return self.cgpa

stu1 = Student("Ram", 9.0)
stu2 = Student("Shyam", 8.4)
stu3 = Student("Hari", 9.2)

print(f"{stu1.get_name()} has cgpa {stu1.get_cgpa()}")
print(f"{stu2.get_name()} has cgpa {stu2.get_cgpa()}")
print(f"{stu3.get_name()} has cgpa {stu3.get_cgpa()}")
