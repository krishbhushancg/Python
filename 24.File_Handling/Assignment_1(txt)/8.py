# 8. Calculate Total and Average Marks
# Read integer marks from marks.txt, one per line. Ignore blank lines. Display the total and average. If no marks exist, display No marks available.

# Input (marks.txt):

# 70
# 80
# 90
# Expected output:

# Total: 240
# Average: 80.0

f=open("marks.txt","r",encoding="utf-8")

total=0
line=0

for i in f:
    line+=1
    total+=int(i)
    
print("total marks:",total)
print("average:",total/line)
f.close()