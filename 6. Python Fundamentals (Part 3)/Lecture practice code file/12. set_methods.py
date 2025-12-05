s = {1, 2, 2, 2, 3}

#add value
s.add(5)
print(s)   # {1, 2, 3, 5}

#remove value
s.remove(1)
print(s)   # {2, 3, 5}

#pop one value
s.pop()
print(s)   # {3, 5}

#clear set
s.clear()
print(s)    # set()



s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 8, 9, 10}

print(s1.union(s2)) #{1, 2, 3, 4, 5, 8, 9, 10}

print(s1.intersection(s2)) #{4, 5}


