# 5. Count consonants
# Read a line of text. Count only letters that are not vowels. Ignore digits, punctuation and spaces.

# Input

# Fast Train 7!
# Output

# Consonants = 6

a="Fast Train 7!"
const=0
for i in a:
    if i.isalpha() and i.lower() not in "aeiou":
        const+=1

print("const",const)