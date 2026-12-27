'''
Functions in Python
- Block of statements that perform a specific task.

----------------------------------------------

def func_name( param1, param2 .. ) :  #Function Definition
    #some work
    return val
func_name( arg1, arg2 .. )#function call

'''
'''
a = 2
b = 4

sum = a + b
print(sum) 

# more lines of code...
a = 20
b = 40

sum = a + b
print(sum)
'''

# Instead of writing same code multiple times for same job ...repeating same lines...we can use 'FUNCTION'

def calc_sum(a , b):   # a,b are the input
    sum = a + b
    print(sum)
    return sum    # sum is the output
    
calc_sum(5,2)   # call the function to perform any operation or work
calc_sum(50,20)
calc_sum(10,2)

# No. of code lines are reduced and redundancy  also reduces

# we can also write in this way

def calc_sum_m2(c,d):
    return c + d

sum = calc_sum_m2(1,2) # 3
print(sum)

'''
def print_hello():
    print("Hello")

print_hello()
print_hello()
print_hello()
print_hello()

'''

# what if i want 10 times or 100 times....
def print_hello():
    print("Hello")

output = print_hello()
print(output) # None ....as function is not returning anything


for i in range(10):
   print_hello()
   

# Average of 3 numbers
def calc_avg(a ,b ,c):
    avg = (a + b + c)/3
    print(avg)
    return avg

calc_avg(2,4,6)
