'''
def calc_prod(a,b):
    print(a * b)
    return a * b

calc_prod() # gives error...2 arguments missing
At this time we will give defualt parameters 
'''

'''
def calc_prod(a= 1,b= 1):
    print(a * b)
    return a * b

calc_prod()
'''

# I can also do this....
'''
def calc_prod(a,b= 1):
    print(a * b)
    return a * b

calc_prod(2) # it will assume a= 2

'''
# but cannot be done opposite...
def calc_prod(a= 1,b):
    print(a * b)
    return a * b

calc_prod(1) # error ....in last it should have default argument
 