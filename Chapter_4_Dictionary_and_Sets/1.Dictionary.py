'''
Dictionary in Python
- Dictionaries are used to store data values in key:value pairs
- They are unordered, mutable(changeable) & don't allow duplicate keys
- Dictionaries are written with curly brackets, and they have keys and values.

"Key":"Value"

- Keys must be unique and immutable (which cannot be changed), while values can be of any data type and can be duplicated.
- A dictionary can be created by placing a comma-separated sequence of key-value pairs within curly braces
'''

dict = {
    "name": "Tony Stark",
    "superhero": "Iron Man",
    "suit": "Mark 85",
    "AI_assistant": "JARVIS",
    "power_source": "Arc Reactor",
    # We can have different data types as values in a dictionary, such as strings, integers, lists, or even other dictionaries.
    # We can also have lists as values in a dictionary, where a key can have multiple values associated with it.
    "enemies": ["Thanos", "Loki", "Ultron"],
    "movies": ["Iron Man", "Iron Man 2", "Iron Man 3", "Avengers: Endgame"],
    
    # Tuple inside dictionary
    "suit_details": ("Red", "Gold", 85, "Advanced Technology"),
    
    # We can also have nested dictionaries as values, where a key can have another dictionary as its value. For example:
    "allies": {
        "War Machine": "James Rhodes",
        "Black Widow": "Natasha Romanoff"
    },
    
    # Key can be of any immutable data type, such as strings, numbers, or tuples.
    12: "This is a number key",
    (1, 2): "This is a tuple key",
    12.9: "This is a float key",
    True: "This is a boolean key",
    # "name": "This is a duplicate key"  # This will overwrite the previous "name" key
    
}

print(dict)
print(type(dict))
print(dict["name"])  # Accessing value using key
# print(dict["Surname"])  # This will raise a KeyError since "Surname" key does not exist in the dictionary

dict["name"] = "Tony Stark_Billionaire"  # Updating value of existing key
print(dict)

dict["Famous_quote"] = "I am Iron Man🦸"  # Adding new key-value pair
print(dict)


null_dict = {}  # Empty dictionary
# print(null_dict) #printing empty dictionary

null_dict["Name"]="Peter Parker"  # Adding new key-value pair to empty dictionary
print(null_dict)


'''
NESTED DICTIONARY
- A nested dictionary is a dictionary that contains another dictionary as a value for one of its keys 
- Nested dictionaries can be useful for representing complex data structures, such as hierarchical relationships or multi-level data.
- We can access the values of a nested dictionary by using multiple keys, separated by square brackets
- For example, to access the value of the "Black Widow" key in the "allies" dictionary, we can use the following syntax:
dict["allies"]["Black Widow"]

'''
print("Allies of Iron Man:", dict["allies"]) # Accessing the nested dictionary
print("Black Widow's real name:", dict["allies"]["Black Widow"]) # Accessing a specific value within the nested dictionary