'''
WAP to count the number of students with the "A" grade in the following tuple.
["C", "D", "A", "A", "B", "B", "A"]

'''
Grades = ("C", "D", "A", "A", "B", "B", "A")
Grades.count("A") # returns the total number of occurrences of "A" in the tuple, which is 3
print("The number of students with A grade is:", Grades.count("A"))