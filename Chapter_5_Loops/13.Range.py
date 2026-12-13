'''
range()

Range functions returns a sequence of numbers, starting from 0 by default, and increments by
1 (bv default), and stops before a specified number.

e.g range(5)
start = 0
step size = 1
end = 5

OUTPUT:
0,1,2,3,4


'''
seq = range(5)
# print(range(5))
print(seq[0])
print(seq[1])
print(seq[2])
print(seq[3])
print(seq[4])
# print(seq[5]) # IndexError 

print("______________________________")

# We can use loops here....

# for i in seq : # instead of this we can directly write...
for i in range(5): # range(stop)
    print(i)

print("______________________________")

for i in range(2,10): # range(start,stop)
    print(i)

print("______________________________")

for i in range(2,10,2): #range( start?, stop, step?)
    print(i)
    
print("______________________________")

# Print all Even numbers from 1 to 100

print("List of Even Numbers:")
for i in range (2,101,2):
    print(i)

print("______________________________")

# Print all Odd numbers from 1 to 100
print("List of Odd Numbers:")
for i in range (1,100,2):
    print(i)
