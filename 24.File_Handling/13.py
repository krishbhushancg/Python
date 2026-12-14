# 13. Search for a Word
# Read message.txt and count how many times the given word appears as a complete whitespace-separated word, ignoring letter case. Assume the input contains no punctuation.

# Input (message.txt):

# Python is fun
# python is useful
# Python programming
# Search word: python

# Expected output:

# Occurrences: 3

f=open("./message1.txt","r",encoding="utf-8")

n=input("enter word: ").strip()
count=0

for i in f:
    if n.lower() in i.lower():
        count+=1

print("occurences:",count)

f.close()