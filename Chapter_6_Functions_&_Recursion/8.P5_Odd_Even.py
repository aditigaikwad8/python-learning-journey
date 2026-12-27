'''
Write a program that takes an integer as input and passes it to a user-defined function.
The function should check whether the given number is odd or even.

--> If the number is odd, return the string "ODD".
--> If the number is even, return the string "EVEN".

'''
n = int(input("Enter Number: "))

def odd_even(n): # Function Defination
    if(n % 2 == 0):
        print("EVEN")
    else:
        print("ODD")

odd_even(n) # Function Call