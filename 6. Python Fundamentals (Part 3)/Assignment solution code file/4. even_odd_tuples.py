'''
Q4. Given a tuple of integers, create:
•	A tuple of all even numbers
•	A tuple of all odd numbers
'''


tup = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
even_l = []
odd_l = []

for i in tup:
    if (i%2==0):
       even_l.append(i)
    else:
        odd_l.append(i)

even_tup = tuple(even_l)
odd_tup = tuple(odd_l)

print(type(even_tup))
print(even_tup)

print(type(odd_tup))
print(odd_tup)
