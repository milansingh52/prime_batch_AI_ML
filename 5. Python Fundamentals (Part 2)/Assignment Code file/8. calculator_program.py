'''
Q8. Letʼs create a Simple Calculator that performs arithmetic operations. 
Create a function calculator(a, b, operation) that performs 
addition, subtraction, multiplication, or division based on the operation parameter.
'''
def calculator(a, b, operation):
    match operation:
        case "+":
            print(a+b)
        case "-":
            print(a-b)
        case "*":
            print(a*b)
        case "/":
            print(a/b)
        case _:
            print("wrong operation!")

n1 = float(input("enter n1: "))
n2 = float(input("enter n2: "))
opr = input("enter operation: ")

calculator(n1, n2, opr)