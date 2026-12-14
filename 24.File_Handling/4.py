# 4. Read All Lines as a List
# Use readlines() to read colors.txt and print the resulting list. Assume every input line ends with a newline.

# Input (colors.txt):

# Red
# Green
# Blue
# Expected output:

# ['Red\n', 'Green\n', 'Blue\n']

f=open("colors.txt","r",encoding="utf-8")

print(f.readlines())
f.close()