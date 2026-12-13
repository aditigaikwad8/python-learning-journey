'''
WAP to find the factorial of first n numbers. (using for)

'''
n = int(input("Enter number to find its factorial: "))

fact = 1 # 0 taken the result will be 0

for i in range(1,n+1):
    fact *= i
    
print("The factorial of", n, "is:", fact)