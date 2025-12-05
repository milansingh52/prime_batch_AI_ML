'''
Q9. Given a list, print all elements that appear more than once in the list. [Hint - use sets]
'''

list1 = [1, 2, 1, 4, 5, 6, 2, 6, 7, 2, 9, 3]
s = set()
for i in range(0, len(list1)):
    a = list1[i]
    for j in range(i+1, len(list1)):
        if a == list1[j]:
            s.add(list1[j])

print(s)