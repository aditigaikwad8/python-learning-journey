'''
Set Methods in Python

- set.add(el) #adds an element
- set.remove( el) #removes the element
- set.clear() #empties the set
- set.pop() #removes a random value
'''
collection = set()

collection.add(1)
collection.add(2)
collection.add(2) # this will be ignored as it is duplicated.
collection.add("Python") # We can add string to the set
collection.add((10,9,8,7)) # We can add tuple to set

# collection.add([99,98,97,96]) # We cannot add list to the set as it will give TYPE_ERROR...as it can be changed 

'''
We can add immutable to set as it has hashvalue which is same
immutable--->hashvalue
If we have 2 values as 1 and 1 they will have same hashvalue

but ,now think of list 
list1 is [1,2]
list2 is [1,2]
now if list2 is changed to [1,2,3]
then it will have different hash value

so that is the reason set has immutable and hashable values

Unhashable => Dict,lists,set

'''
collection.remove(2) # This will remove 2 from set
# collection.remove(7) # This will raise a KeyError because 7 does not exist in the set.


'''
print(collection)
print(len(collection)) 
RESULT:
    {(10, 9, 8, 7), 1, 'Python'}
    3
'''
collection.clear() #empties the set
print(collection)
print(len(collection))
'''
RESULT:
    set()
    0
'''

collection2 = {"Hello","now","we","are","studying","Set","Methods","in","Python"}
print(collection2.pop()) # Removes random values
print(collection2.pop())

'''

Now ,Let's see 2 important methods related to set
 
- set.union( set2) #combines both set values & returns new
- set.intersection( set2) #combines common values & returns new

'''
set1 = {1,2,3,4}
set2 = {3,4,5,6}

print(set1.union(set2)) # {1,2,3,4,5,6}
print(set1)
print(set2)
print(set1.intersection(set2)) #{3, 4}

