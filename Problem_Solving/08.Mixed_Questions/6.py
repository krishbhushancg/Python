# 6. Check the case of letters
# Read a product code. Count uppercase and lowercase letters separately. Ignore all other characters.

# Input

# AbC-12xYz
# Output

# Uppercase = 3
# Lowercase = 3

a="AbC-12xYz"
upper=0
lower=0
for i in a:
    if i.isalpha() and i.isupper():
        upper+=1
    if i.isalpha() and i.islower():
        lower+=1

print("upper",upper)
print("lower",lower)