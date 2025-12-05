'''
Q7. Write a program that takes a string from the user and prints the number of spaces in the string.
'''

inp_str = input("enter strings: ")
count = 0
for s in inp_str:
    if s == ' ':
        count += 1

print(f"total spaces in this string = {count}")