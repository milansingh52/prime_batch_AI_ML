# with open("sample.txt", "r") as f:
#     data = f. read()

# word_list = []
# count = 1
# word = ""
# for i in data:
#     if i == "\n":
#         count +=1
#     if i == " " or i=="\n":
#         word_list.append(word)
#         word = ""
#     elif i != " ":
#         word+=i
#         if word=="python" or word == "Python":
#             print(f"{word} is in line no {count}")

data = True
line = 1
word = "Python"

with open("sample.txt", "r") as f:
    while data:
        data = f.readline()

        if word in data:
            print(f"{word} found in line {line}")
            break
        
        line += 1

