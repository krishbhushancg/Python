# 12. Remove Blank Lines
# Read raw.txt and create clean.txt containing only non-blank lines. Treat lines containing only spaces as blank. Preserve the order and text of the remaining lines.

# Input (raw.txt):

# Python

# Git
   
# HTML
# Expected file content (clean.txt):

# Python
# Git
# HTML

f=open("./raw.txt","r",encoding="utf-8")
g=open("clean.txt","w",encoding="utf-8")

for i in f:
    if i.strip():
        g.write(i)


f.close()
g.close()