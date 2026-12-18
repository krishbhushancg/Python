# 9. Copy File Contents
# Read source.txt and copy its entire text into destination.txt using with open(). Replace any existing destination content. Preserve blank lines.

# Input (source.txt):

# Learning Python

# File handling is useful
# Expected file content (destination.txt):

# Learning Python

# File handling is useful

f=open("./source.txt","r",encoding="utf-8")

a=f.read()
f.close()
g=open("destination.txt","a",encoding="utf-8")
g.write(a)
g.close()
