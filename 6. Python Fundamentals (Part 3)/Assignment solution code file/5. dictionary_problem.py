'''
Q5. Create a dictionary where:
•	Keys = student names
•	Values = marks (integer)
Write a menu-based program where user presses a key (ʼAʼ, ‘Bʼ, ‘Cʼ, ‘Dʼ) depending on the operation they want to perform on the dictionary:
1.	Add a student
2.	Update marks
3.	Search for a student
4.	Display all students and marks
'''
dict = {
    "Ram": 95,
    "Hari": 80,
    "Shyam": 67,
    "Gita": 44,
    "Rita": 99
}

while(True):
    print('1. Add a student')
    print('2. Update marks')
    print('3. Search for a student')
    print('4. Display all students and marks')
    opt = int(input("\nChoose Menu: "))

    match opt:
        case 1:
            print("---------------------")
            name = input("Enter name: ") 
            marks = int(input("Enter marks: "))
            temp = 0
            for i in dict:
                if i == name:
                    n = input("Name is already exist. Do you want to update? Yes/No: ")
                    if (n == "Yes" or n == "yes"):
                        dict.update({
                                name: marks
                            })
                        break
                    else:
                        temp = 1
                        break
                        
            if temp == 0:
                dict.update({
                        name: marks
                    })
            print("\nStudent Add successfully!")
            print("---------------------\n")
    
        case 2:
            print("---------------------")
            uname = input("Search student name for update: ")
            temp = 0
            for i in dict:
                if i == uname:
                    marks = int(input("Enter Marks: "))
                    dict.update({
                        uname: marks
                    })
                    print("Student marks update successfully !")
                    temp = 1
                    break

            if temp == 0:
                print("Student name not found!")
            
            print("---------------------\n")

        case 3:
            print("---------------------")
            sname = input("Enter Student Name: ")
            for i in dict:
                if sname == i:
                    print("Name \t Marks")
                    print(i, "\t", dict[i])
                    break
            print("---------------------\n")

        case 4:
            print("---------------------")
            print("Name \t Marks")
            for i in dict:
                print(i, "\t", dict[i])
            print("---------------------\n")
            
