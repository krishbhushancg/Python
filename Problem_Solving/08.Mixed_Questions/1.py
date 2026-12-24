# Strings
# 1. Count letters
# Read a line of text. Count only the letters. Ignore spaces, digits and punctuation.

# Input

# Room 12-B!
# Output

# Letters = 5

a="Room 12-B!"

count=0
for i in a:
    if i.isalpha():
        count+=1
print("letters=",count)
        