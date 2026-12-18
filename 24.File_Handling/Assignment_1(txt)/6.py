# 6. Count Lines in a File
# Read notes.txt using with open() and count its lines, including blank lines. An empty file should produce zero.

# Input (notes.txt):

# Python is easy

# Files store data
# Expected output:

# Total lines: 3

with open("notes.txt","r",encoding="utf-8") as f:
    count=0
    for i in f:
        count+=1
    print(count)
f.close()