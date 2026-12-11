'''
Break : used to terminate the loop when encountered.

'''
i = 1
while i <= 5:
    print(i)
    if (i == 3):
        break
    i += 1

print("End of Loop")



'''
Important difference:
- break = Exit the entire loop.
- continue = Skip the current iteration and move to the next iteration.

'''
# Similarly we can implement in earlier example...


'''
Search for a number x in this tuple using loop:

(1, 4, 9, 16, 25, 36, 49, 64, 81,100)

'''
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81,100)

x = 36
i = 0 # Initialization

while i < len(nums):
    if(nums[i] == x ):
        print("FOUND at idx",i)
        break # We can break here
    else:
        print("Finding....")
    i += 1
    
print("END of Loop")
    