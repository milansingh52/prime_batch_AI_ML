'''
Q7. Ask the user for a temperature in Celsius (string input). 
Convert it to float, then calculate and print temperature in Fahrenheit.
Conversion formula: Fahrenheit Temp = (Celsius Temp ∗ (9/5)) + 32
'''

c = float(input("enter temperature in celsius: "))

f = (c * (9/5)) + 32

print("Fahrenheit = ", f)