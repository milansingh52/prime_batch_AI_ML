'''
Q1. Create a program that:
1.	Opens a file "names.txt" in write mode
2.	Writes 5 names (one per line) entered by the user
3.	Then opens the same file in read mode and prints all names
'''

# Step 1: Open file in write mode
with open("files/names.txt", "w") as f:
    print("Enter 5 names:")
    for i in range(5):
        name = input("Enter name: ")
        f.write(name+"\n")

# Step 2: Open same file in read mode and print contents
print("\nNames stored in the file:")
with open("files/names.txt", "r") as f:
    print(f.read())
