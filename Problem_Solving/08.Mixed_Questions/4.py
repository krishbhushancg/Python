# 4. Count vowels
# Read a line of text. Count all vowels, including repeated vowels. Ignore non-letter characters.

# Input

# AUDIO 2.0!
# Output

# Vowels = 5

a="AUDIO 2.0!"
vowel=0
for i in a:
    if i in "aeiou" or i in "AEIOU":
        vowel+=1

print("vowel",vowel)