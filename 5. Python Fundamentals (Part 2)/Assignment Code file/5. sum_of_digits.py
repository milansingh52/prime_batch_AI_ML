'''
Q5. Write a function to return the sum of digits of a number, n.
'''
def cal_sum_of_digits(n):
    sum = 0
    while(n!=0):
        sum = sum + (n%10)
        n   = int(n/10)
    return sum

n = 1234
ans = cal_sum_of_digits(n)
print(ans)