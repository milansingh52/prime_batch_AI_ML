'''
Q6. Write a program to swap values of two numbers entered by the user.
'''

n1 = int(input("enter n1: "))
n2 = int(input("enter n2: "))

print("before swapping n1 =", n1, " n2 =", n2)

temp = n1
n1   = n2
n2   = temp

print("after swapping n1 =", n1, " n2 =", n2)