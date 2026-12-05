
# Tuple Methods

tup = (2,1,3,1)

tup.index(1) # returns the index of first occurrence of 1 in the tuple, which is 1
tup.count(1) # returns the total number of occurrences of 1 in the tuple, which is 2

# If we have to find the element 2 in below tuple
tup2 = (1,2,3,4)
print(tup2.index(2)) # returns the index of 2 in the tuple, which is 1

# If we have count the number of times 2 occured in a tuple
tup3 = (1,2,3,4,2,2)
print(tup3.count(2)) # returns the total number of occurrences of 2 in the tuple, which is 3