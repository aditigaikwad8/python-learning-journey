# WAP to ask the user to enter names of their 3 favorite movies & store them in a list.

# list = []

# a = input("Enter the name of your first favorite movie: ")
# b = input("Enter the name of your second favorite movie: ") 
# c = input("Enter the name of your third favorite movie: ")

# list.insert(0, a)
# list.insert(1, b)
# list.insert(2, c)
# print(list)

# Here we are using insert() method to add the elements to the list. 
# We can also use append() method to add the elements to the list.
'''
list.append(a)
list.append(b)  
list.append(c)
print(list)
'''

movies = []
movies.append(input("Enter the name of your first favorite movie: "))
movies.append(input("Enter the name of your second favorite movie: "))  
movies.append(input("Enter the name of your third favorite movie: "))
print(movies) 
# This method is better than insert() method as we don't have to specify the index where we want to add the element.
# It will automatically add the element at the end of the list.
  

'''
# We can also use list comprehension to create a list of favorite movies.
movies = [a, b, c]
print(movies)

# What is list comprehension?
# List comprehension is a concise way to create lists in Python. It allows us to create a new list by applying an expression to each item in an existing iterable (like a list, tuple, or string) and optionally filtering the items based on a condition. The syntax for list comprehension is:
# new_list = [expression for item in iterable if condition] 

'''

