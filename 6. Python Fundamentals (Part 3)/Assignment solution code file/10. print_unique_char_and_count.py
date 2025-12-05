s = input("Enter a string: ")
unique_chars = set(s)

print("Unique Characters")
for ch in unique_chars:
    print(ch)

print("Count of Unique Characters: ", len(unique_chars))