'''
Figure out a way to store 9 & 9.0 as separate values in the set.
(You can take help of built-in data types)
'''
# METHOD 1: Save another value as string

values = {9,"9.0"}

print(values)

# METHOD 2:Using built-in data types
values1 = {
    ("float", 9.0),
    ("int", 9)
}
print(values1)