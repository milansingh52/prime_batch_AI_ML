'''
Q9. Write a function is_prime(n) that returns True if n is a prime number and False otherwise, using a loop.
[Hint –
1.	We only check prime for 2 or numbers greater than 2.	2 is the smallest prime number.
2.	A non-Prime number, n , will always get divided by atleast one number in range [2, n-1].
Eg - For number	 9 weʼll check in range (2, 8) & itʼll get divided by 3. So	9 is non-prime & weʼll return false for it.
For number 7 weʼll check in range (2, 6) & it wonʼt get divided by any. So 7  is prime & weʼll return true for it. ]
'''

# def is_prime(n):
#     for i in range(2, n):
#         count = 0
#         for j in range(2, i):
#             if i%j == 0:
#                 count = 1
#                 break
#         if count == 0:
#             print(i)

def is_prime(n):
    for i in range(2, n):
        if n%i == 0:
            return False
    return True
        
n = int(input("enter num: "))
ans = is_prime(n)
print(ans)

