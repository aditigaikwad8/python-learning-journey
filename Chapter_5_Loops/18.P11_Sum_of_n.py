'''
WAP to find the sum of first n natural numbers.(Using while)

'''
n = int(input("Enter value: "))

sum = 0
i = 1

while i <= n:
    sum += i 
    i += 1   
print("Total sum = ",sum)

# Using for loop
# sum = 0

# for i in range(1,n+1):
#     sum += 1

# print("Total sum = ",sum)
    
