class Student:
    def __init__(self):  #default constructor
        print("obj is being constructed..")

    def __init__(self, name): #parameterized constructor
        self.name = name
    
    def get_name(self):
        return self.name

stu1 = Student("Milan")

print(stu1.get_name())