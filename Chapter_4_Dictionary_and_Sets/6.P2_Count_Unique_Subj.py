'''

You are given a list of subjects for students. Assume one classroom is required for 1
subject. How many classrooms are needed by all students.

"python", "java", "C++", "python", "javascript",
"java", "python", "java", "C++", "C"

'''

'''
LOGIC:
python -->1
java -->1
C++ -->1
javascript -->1
C -->1
in total we need 5 classrooms

so we need a count ...
so we can use set and take len of that set.

'''

subjects = {
    "python", "java", "C++", "python", "javascript", 
    "java", "python", "java", "C++", "C"
}
print(subjects)
print(len(subjects))
# len(subjects) --> No. of classroom are needed by all students
