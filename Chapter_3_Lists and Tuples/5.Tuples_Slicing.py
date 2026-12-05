tup = (1,2,3,4)
print(tup[1:3]) # prints (2, 3)
print(tup[:3]) # prints (1, 2, 3)
print(tup[1:4]) # prints (2, 3, 4)
print(tup[1:4:2]) # prints (2, 4) ...How it actually works is that it starts from index 1 and goes till index 4 but takes every 2nd element...i.e. it takes index 1 and then skips index 2 and takes index 3 and then stops as it has reached index 4

# Slicing with negative indices
print(tup[-3:-1]) # prints (2, 3)

# Slicing in Tuples is similar to slicing in lists and strings. The syntax is the same, and the behavior is also the same.