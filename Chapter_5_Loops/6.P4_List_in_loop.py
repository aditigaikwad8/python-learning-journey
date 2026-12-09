'''
WAP to print the elements of the following list using a loop:

[1, 4, 9, 16, 25, 36, 49, 64, 81,100]

'''

'''
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]

print(nums[0])
print(nums[1])
print(nums[2])
print(nums[3]) #...print(nums[len(nums)-1])

Instead of this , we will use LOOP

'''
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]

idx = 0
while idx < len(nums):
    print(nums[idx]) # nums[0],nums[1],nums[2],....
    idx += 1


# Similaryly,

heroes = ["IronMan","Thor","Superman","Spiderman"]
#Traverse
idx1 = 0
while idx1 < len(heroes):
    print(heroes[idx1])
    idx1 += 1
    
# Logic is same everywhere
