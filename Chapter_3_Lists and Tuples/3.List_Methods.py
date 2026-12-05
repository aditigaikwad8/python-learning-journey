
'''
LIST METHODS

- are just like function...but are specific to list

'''
list = [2,1,3]

# list.append(4)  # adds one element at the end [2,1,3,4]

# print(list) # this is called mutating the list..i.e.the change

print(list.sort()) # sorts in ascending order ...[1,2,3]

print(list.sort(reverse = True)) #sorts in descending order [3,2,1]



# list.sort prints None because it is a method that mutates the list in place and does not return a new list. 
# The sort() method modifies the original list and returns None.

print(list) # prints the sorted list [1,2,3] or [3,2,1] depending on the previous sort operation

print(list.reverse()) # reverses the list [3,2,1] or [1,2,3] depending on the previous sort operation
print(list) # prints the reversed list [3,2,1] or [1,2,3] depending on the previous sort operation

# index 1 --->5
# list.index(1,5)
# print(list)

list2 = ["Banana", "Apple", "Mango"]
print(list2.sort()) # sorts in ascending order ...['Apple', 'Banana', 'Mango'].....According to ASCII value of first character of string
print(list2) # prints the sorted list ['Apple', 'Banana', 'Mango']


list3 = [2,1,3,1]
list3.remove(1) # removes the first occurrence of the specified value from the list [2,3,1]
print(list3)

list3.pop(2) # removes the element at index 2 from the list [2,3]
print(list3)