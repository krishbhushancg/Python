# 8. Inspect a username
# Read a username. Count uppercase and lowercase letters separately. Ignore digits, underscores and other symbols.

# Input

# Code_Lab42X
# Output

# Uppercase = 3
# Lowercase = 5

a="Code_Lab42X"
upper=0
lower=0
for i in a:
    if i.isalpha() and i.isupper():
        upper+=1
    if i.isalpha() and i.islower():
        lower+=1

print("upper",upper)
print("lower",lower)