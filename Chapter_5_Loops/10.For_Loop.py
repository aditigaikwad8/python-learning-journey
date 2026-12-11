'''
For Loop
- Loops are used for sequential traversal. 
- For traversing list, string, tuples etc.

# For Loop

for el in list:
    #some work

-----------------------------

# For Loop with else

for el in list:
    # some work
else:
    # work when loop ends

'''
# LIST
list = [1,2,3,4]
for num in list:
    print(num)

marvel = ["Iron Man","Avengers EndGame","Avengers DoomsDay","SpiderMan"]
for movie in marvel:
    print(movie)
 
# TUPLE   
tuple = (1,2,3,4,5,6)
for number in tuple:
    print(number)

# STRING
string = "HelloWorld"
for char in string:
    print(char)

print("_____________________")

# FOR Loop with else

word ="Excellent"

for char in word:
    if(char == 'l'):
        print("l found")
        break
    print(char)
else:
    print("END")