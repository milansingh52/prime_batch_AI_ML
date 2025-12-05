# f = open("sample.txt", "a")

# f.write("New text being appended\n to the file")

# f.close()

# f = open("sample2.txt", "x")

# f.write("Some random text")

# f.close()

f = open("sample2.txt", "r+")

f.write("123")
print(f.read())

f.close()