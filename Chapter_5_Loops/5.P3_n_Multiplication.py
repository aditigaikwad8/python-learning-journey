'''
WAP to print the multipilcation table of a number n
'''

# n = 3 # instead of this we can take use input

n = int(input("Enter number to get its table: "))

count = 1

while count <= 10:
    print(n * count)
    count += 1
    
print("We made a table of a number :",n)
