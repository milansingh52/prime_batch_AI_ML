# if statement example
age = 25

if age >= 18:
    print("you can vote")
    print("you can drive")


# if else statement example
age = int(input("Enter age: "))

if age >= 18:
    print("you can vote")
else:
    print("you cannot vote")


# elif statement example
color = input("enter color: ")

if color == "red":
    print("stop")

elif color == "green":
    print("go")

elif color == "yellow":
    print("look")

else:
    print("wrong color for traffic lights")