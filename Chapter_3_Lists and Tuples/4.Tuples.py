tup = (2,1,3,1)
tup1 = ()
print(tup1) 

print(type(tup)) # prints <class 'tuple'>

print(tup[0]) # prints 2
print(tup[1]) # prints 1

# but as we did in list, we can't change the value of tuple as it is immutable
# tup[0] = 5 # This will give error as tuple is immutable

tup2 = ()
print(tup2) # prints ()
print(type(tup2)) # prints <class 'tuple'>

# We have single element tuple also but we need to put a comma after the element otherwise it will be considered as a normal variable
tup3 = (2,)
print(tup3) # prints (2,)
print(type(tup3)) # prints <class 'tuple'>

# Why to put comma after single element tuple? Because if we don't put comma then it will be considered as a normal variable and not a tuple
tup4 = (2)
print(tup4) # prints 2
print(type(tup4)) # prints <class 'int'>

# for multiple values we can add comma or not ...
tup5 = (1,2,3,4)
tup6 = (1,2,3,4,) # Both will work perfect
