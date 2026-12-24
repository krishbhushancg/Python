# 7. Analyse a signboard
# Read a signboard message. Count vowels and consonants separately. Treat uppercase and lowercase letters alike. Ignore spaces, digits and punctuation.

# Input

# Gate 4: Open!
# Output

# Vowels = 4
# Consonants = 4

a="Gate 4: Open!"


vowel=0
const=0

for i in a:
    if i.isalpha() and i.lower() in "aeiou":
        vowel+=1
    if i.isalpha() and i.lower()  not in "aeiou":
        const+=1
        
print("vowel",vowel)
print("consonant",const)