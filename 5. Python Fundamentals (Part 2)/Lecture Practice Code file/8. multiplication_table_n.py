# i = 1
# while(i<=10):
#     print(i)
#     if (i==6):
#         break
#     i+=1

i = 1
while(i <= 10):
    if(i % 3 == 0):
        i+=1
        continue
    print(i)
    i+=1
    
print("outside loop...")