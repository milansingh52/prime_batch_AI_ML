# marks = [99, 95, 56, 92, 55]

# print(marks)  # [99, 95, 56, 92, 55]
# print(len(marks)) # 5
# print(marks[3])  # 92


# marks = [99, 89, 100, 65, 92, "abc", 100.99]

# print(marks)       # [99, 89, 100, 65, 92, 'abc', 100.99]
# print(type(marks)) # <class 'list'>

marks = [99, 89, 100, 65, 92, "abc", 100.99]

print(marks[2:5]) #[100, 65, 92]
print(marks[5: len(marks)]) #['abc', 100.99]
print(marks[-5: -2]) #[100, 65, 92]