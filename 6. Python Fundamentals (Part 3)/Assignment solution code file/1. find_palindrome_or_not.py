'''
Q1. Ask the user for a string and check whether it is a palindrome or not.
A palindrome is a string which is same when we read it forward & backward. Eg - “madam”, “racecar” etc.
[Hint - A palindrome string is equal to the reversed version of the string. We can use a loop to reverse the string manually. ]
'''

s1 = input("enter a string: ")
s2 = s1
p = True

for i in range(0, len(s1)):
    if s1[i] != s2[len(s1)-i-1]:
        p = False
        break

if(p==True):
    print("String is Palindrome!")
else:
    print("String is not Palindrome!")