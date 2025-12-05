'''
Q10. Take a decimal number as input (like 45.78 ) and output its:
•	integer part - 45 
•	fractional part - .78
'''

n = float(input("enter any decimal number: "))

int_part = int(n)
frac_part = n - int_part
print(frac_part)