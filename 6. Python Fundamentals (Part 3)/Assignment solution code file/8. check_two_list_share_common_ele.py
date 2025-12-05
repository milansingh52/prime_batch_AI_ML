'''
Q8. Write a program to check whether two lists share no common elements.
# share no common elements list1 = [1, 2, 3, 4] list2 = [5, 6, 7, 8]
# share common elements list1 = [1, 2, 3] list2 = [3, 4]
[Hint - use sets]
'''

list1 = [1, 2, 3, 4] 
list2 = [5, 6, 7, 8]

# list1 = [1, 2, 3] 
# list2 = [3, 4]

s = set(list1 + list2)

if len(s) == len(list1) + len(list2):
    print("no share common element.")
else:
    print("share common element.")


# flag = False
# for i in list1:
#     for j in list2:
#         if i == j:
#             print("share common element.")
#             flag = True
#             break

# if flag == False:
#     print("no share common element.")
