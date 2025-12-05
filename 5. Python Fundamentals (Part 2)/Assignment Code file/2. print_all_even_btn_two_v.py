'''
Q2. Write a function that takes two integers a and b and 
prints all even numbers between them (inclusive).
'''

def print_even_odd(a, b):
    for i in range(a, b+1):
        if i%2 == 0:
            print(i)


a = int(input("enter num1: "))
b = int(input("enter num2: "))
print_even_odd(a,b)