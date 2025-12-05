# list1 = [1, 2, 7] 
# list2 = [2, 4, 5]

# list3 = list1 + list2
# list3.sort()
# print(list3)

#declare list
list1 = []
list2 = []
list3 = []

#input for list1
for i in range(3):
    l = int(input("enter num for list1: "))
    list1.append(l)
print("")

#input for list2
for i in range(3):
    l = int(input("enter num for list2: "))
    list2.append(l)

#merge list
for i in range(len(list1) + len(list2)):
    if(i < len(list1)):
        list3.append(list1[i])
    else:
        list3.append(list2[i-3])

#print merge list
print("\nMerge list: ")
print(list3)

#print sort list
print("Sort list: ")
list3.sort()
print(list3)