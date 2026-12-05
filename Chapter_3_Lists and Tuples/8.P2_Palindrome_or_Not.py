'''
WAP to check if a list contains a palindrome of elements. (Hint: use copy( ) metho

[1, "abc", "abc", 1]

[1, 2,3, 2, 1]

'''

# Palindrome is a sequence that reads the same backward as forward.
# For example, "abcba" is a palindrome because it reads the same backward as forward.

list1 = [1,2,3]
# list2 = [1,2,1]
# list2 = ["m","a","a","m"]
# list2 = [1,2,3,2,1]


copy_list1 = list1.copy()
copy_list1.reverse()
if copy_list1 == list1:
    print("List 1 is a palindrome")
else:
    print("List 1 is not a palindrome")


copy_list2 = list2.copy()
copy_list2.reverse()
if copy_list2 == list2:
    print("List 2 is a palindrome")
else:
    print("List 2 is not a palindrome") 
    
# The core logic is to create a copy of the list, reverse it and then compare it with the original list. 
# If both are same then the list is a palindrome otherwise not.