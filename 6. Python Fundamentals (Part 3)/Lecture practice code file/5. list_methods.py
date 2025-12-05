nums = [1, 2, 3]

#append 4
nums.append(4)  #[1, 2, 3, 4]
print(nums)

#insert
nums.insert(2, 10) #[1, 2, 10, 3, 4]
print(nums)

#sort
nums.sort()
print(nums) # [1, 2, 3, 4, 10]

nums.sort(reverse=True)
print(nums) # [10, 4, 3, 2, 1]

#reverse
nums.reverse()
print(nums) # [1, 2, 3, 4, 10]
