
'''
Q4. Write a function to return the count the number of digits in a number, n.
'''

def count_digit(n):
    i = 0
    while(n!=0):
        i += 1
        n = int(n/10)
    return i

n = 312453345
ans = count_digit(n)
print("Total digit is : ", ans)