# Count all whitespace-separated words in story.txt. Ignore extra spaces and blank lines.

# Input (story.txt):

# Python is fun
# I love coding
# Expected output:

# Total words: 6

f=open("./story.txt","r",encoding="utf-8")

count=0

for i in f:
    for j in i.split():
        count+=1 

print("total words:",count)
f.close()