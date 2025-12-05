try:
    x = int(input("enter x: "))
    ans = 10/x

except ZeroDivisionError:
    print("Divide by o is not allowed")

except ValueError:
    print("Invalid Error")

else:
    print(f"ans = {ans}")

