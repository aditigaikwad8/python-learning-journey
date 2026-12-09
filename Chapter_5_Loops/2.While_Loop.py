'''
while Loops

while condition:
    # some work
'''
count = 1
while count <= 5 :
    print("Hello")
    count += 1

print(count)

'''
How while loop works?
- A while loop executes a block of code repeatedly as long as the condition is True.
- First, Python checks the condition.
- If the condition is True, the loop body executes.
- After execution, the condition is checked again.
- If the condition becomes False, the loop stops.
- If the condition never becomes False, it creates an infinite loop.

'''

'''

Count is an Iterator...Running in Loop is called Iteration.

'''
i = 1 # 'i' is the iterator
while i <= 5:
    print("World")
    i += 1 
    
'''
a = 1
while a <=10000:
    print("Python",a)
    a += 1
'''

# Print number from 1 to 5
print("Print 1 to 5")
p = 1
while p <= 5:
    print(p)
    p += 1
print(" Loop Ended ")

print("Print 5 to 1")
v = 5
while v >= 1:
    print(v)
    v -= 1
print(" Loop Ended ")

