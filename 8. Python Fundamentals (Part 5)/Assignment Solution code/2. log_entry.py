'''
Q2. Create a program that:
1.	Opens a file "log.txt" in append mode
2.	Adds a new log entry (like "Program run successfully")
3.	Opens the file in read mode and prints all logs
'''

# Step 1: Open file in append mode and add a log entry
with open("files/log.txt", "a") as f:
    f.write("Program run successfully!\n")
    f.write("New program run successfully!\n")

# Step 2: Open file in read mode and print all logs
print("Log entries:")
with open("files/log.txt", "r") as f:
    print(f.read())