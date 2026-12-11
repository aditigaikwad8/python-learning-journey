'''
Continue : terminates execution in the current iteration & continues execution of the loop
with the next iteration.

'''
i = 0
while i<=5:
    if(i == 3):
        i += 1
        continue # skip
    print(i)
    i += 1


print("-----------------------------------")

'''
break

- Terminates the entire loop.
- Control moves outside the loop.
- No further iterations.


continue

- Skips the current iteration.
- Control goes back to the loop condition.
- Next iteration continues.

'''

# To print all odd numbers from 1 to 10 
o = 1
while o <= 10:
    if(o % 2 == 0):
        o += 1
        continue # skip
    print(o)
    o += 1
    