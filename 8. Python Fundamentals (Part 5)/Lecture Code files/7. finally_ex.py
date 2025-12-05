try:
    x = int(input("enter x: "))
    ans = 10/x

except ZeroDivisionError:
    print("Divide by 0 is not allwoed")

except ValueError:
    print("Invalid value")

else:
    print(f"ans = {ans}")

finally:    # always execute
    print("End of program")