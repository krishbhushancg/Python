# 2. Count digits and spaces
# Read a line of text. Count digits and spaces separately. Count each digit of a number.

# Input

# Bus 24 at 9
# Output

# Digits = 3
# Spaces = 3


a="Bus 24 at 9"
space=0
digit=0
for i in a:
    if i==" ":
        space+=1
    if i.isdigit():
        digit+=1

print("digits",digit)
print("space",space)