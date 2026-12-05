# Similar to string slicing

# list_name[starting_idx : ending_idx] # ending_idx is not included


marks = [87,64,33,95,76]

print(marks[1:4]) # prints elements from index 1 to 3 [64,33,95]
print(marks[ :4]) # prints elements from index 0 to 3 [87,64,33,95]
print(marks[1: ]) # prints elements from index 1 to last index [64,33,95,76]
print(marks[-3:-1]) # prints elements from index -3 to -2 [33,95]