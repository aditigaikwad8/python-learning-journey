'''
Sets in Python
- A set is a collection of unique elements in Python.
- Sets are unordered, mutable & don't allow duplicate elements.
- Each element in a set is unique, meaning that no two elements can have the same value.
- Sets are defined using curly braces {} or the set() constructor.
- We can store different data types in a set, such as strings, numbers, or tuples.
- But we cannot store list or dictionary in a set, as they are mutable and unhashable.
- Sets are mutable but each element in that is immutable.

# What is unhashable?
- In Python, an object is considered unhashable if its value can change over time, making it unsuitable for use as a key in a dictionary or as an element in a set.
- Lists and dictionaries are mutable, meaning their contents can be modified after creation. This mutability makes them unhashable, as their hash value can change when their contents change.

# On the other hand, immutable objects like strings, numbers, and tuples have a fixed value and are hashable, making them suitable for use as keys in dictionaries or elements in sets.

'''
collection = {1,2,3,4,"Hello","World"}

print(collection)
print(type(collection))

# If we try to add a duplicate element to a set, it will be ignored, and the set will remain unchanged.
set1 = {1,2,2,3,4,"Hello","World","World"}
print(set1)  # Output: {1, 2, 3, 4, 'Hello', 'World'}

print(len(set1))  # Output: 6, as there are 6 unique elements in the set
# len() function is used to get the number of unique elements in a set.
'''
empty_set = {}  # This will create an empty dictionary, not a set
print(type(empty_set))  # Output: <class 'dict'>
'''
# To create an empty set, we use the set() constructor
empty_set = set()
print(type(empty_set))  # Output: <class 'set'>