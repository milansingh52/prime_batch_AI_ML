'''
Q9. Ask the user for: Principal (P), Rate (R), Time (T). Convert all to float and compute simple interest: 
    SI = (P ∗ R ∗ T )/100
'''

P = float(input("enter principle: "))
R = float(input("enter rate: "))
T = float(input("enter time: "))

SI = (P * R * T) / 100

print("Simple Interest is: ", SI)