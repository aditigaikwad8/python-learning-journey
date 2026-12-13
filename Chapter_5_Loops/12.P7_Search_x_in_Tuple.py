'''
Search for a number x in this tuple using loop:

[1, 4, 9, 16, 25, 36, 49, 64, 81,100]

'''
tuple = (1, 4, 9, 16, 25, 36, 49, 64, 81,100,49)
x = 49
idx = 0

for num in tuple:
    if(num == x):
        print("Num found at index:",idx)
        # break # if we want our number to be print only once then use 'break'
    idx += 1

# This is called Linear Search