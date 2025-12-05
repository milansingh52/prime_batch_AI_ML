'''
| Concept: Encapsulation
Q3. Create a class Student with private attributes _name, _roll_no, and _marks. 
Provide getter and setter methods with validation 
(e.g., marks cannot be negative, roll number has to be between 1 & 100 & name cannot be empty).
'''

class Student:
    def __init__(self, name, roll_no, marks):

        # private attribute
        self.__name = None
        self.__roll_no = None
        self.__marks = None

        # use setters to validate during object creation
        self.set_name(name)
        self.set_rollno(roll_no)
        self.set_marks(marks)

    def set_name(self, name):
        if name == "":
            print("Name cannot be empty!")
        else:
            self.__name = name
    
    def get_name(self):
        return self.__name
    
    def set_rollno(self, roll_no):
        if (roll_no < 0 or roll_no > 100):
            print("Roll number has to be between 1 & 100")
        else:
            self.__roll_no = roll_no

    def get_rollno(self):
        return self.__roll_no
    
    def set_marks(self, marks):
        if (marks < 0):
            print("Marks cannot be negative.")
        else:
            self.__marks = marks
    
    def get_marks(self):
        return self.__marks

s1 = Student("Milan", 57, 99)

print(s1.get_name())
print(s1.get_rollno())
print(s1.get_marks())