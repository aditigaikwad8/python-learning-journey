# Dictionary Methods in Python

student = {
    "name": "Peter Parker",
    "age": 18,
    "grade": "A",
    "subjects": ["Math", "Science", "English"],
    "address": {
        "street": "20 Ingram Street",
        "city": "Queens",
        "state": "NY"
    }
}

print(student.keys())  # Returns a view object of all keys in the dictionary...
'''
what is a view object?
- A view object is a dynamic view of the dictionary's keys, values, or items.
- It reflects changes made to the dictionary, meaning if you add or remove items from the dictionary, the view object will automatically update to reflect those changes. 
- However, it does not support indexing or slicing like a list.
'''

# we can cnvert this dict into a list or tuple..
# Typecasting in dictionaries
print(list(student.keys()))  # Converts keys to a list

# If I want to find out total number of keys in the dictionary, I can use len() function
print(len(student.keys())) # this will return the total number of keys in the dictionary, which is 5 in this case.
'''
- student.keys() returns a dict_keys view object containing all the keys.
- len() directly counts the number of keys.
- No list is created.
'''
# len(student.keys()) uses less memory because it counts keys directly without creating a new list.


print(len(list(student.keys()))) # this will also return the total number of keys in the dictionary, which is 5 in this case.
# the difference between the two is that the first one returns a view object, while the second one returns a list.
'''
- student.keys() returns all the dictionary keys.
- list() converts those keys into a list.
- len() counts the elements in that list.
'''


print(student.values())  # Returns a view object of all values in the dictionary
print(list(student.values()))  # Converts values to a list

print(student.items())  # Returns a view object of all key-value pairs in the dictionary...in the form of a list of tuples
print(list(student.items()))  # Converts key-value pairs to a list of tuples

pairs = list(student.items())
print(pairs[0])  # Accessing the first key-value pair as a tuple    
print(pairs[0][0])  # Accessing the key of the first key-value pair
print(pairs[0][1])  # Accessing the value of the first key-value pair

# For returning the key according to value we have a method...
# myDic.get("key") - Returns the value for the specified key if the key is in the dictionary, else returns None.
# or another method is d["key"]--->value

print(student["name"])
print(student.get("name"))

# print(student["name2"]) # This will raise a KeyError because "name2" does not exist in the dictionary.
print(student.get("name2")) # This will return None because "name2" does not exist in the dictionary.

student.update({"City": "New York"})  # Updates the dictionary with a new key-value pair
print(student)

# we can also do this
new_dict = {"phone": "123-456-7890", "email": "peter.parker@spiderman.com"}
student.update(new_dict)
print(student)

print("--------------------------------------------------------------------------")
'''
new_dict1 = {"name": "Peter3"}
student.update(new_dict1)
print(student)  # Updates the value of the existing key "Name" to "Peter3"
'''

