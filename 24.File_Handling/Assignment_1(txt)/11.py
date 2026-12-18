# 11. Separate Even and Odd Numbers
# Read integers from numbers.txt, one per line. Write even numbers to even.txt and odd numbers to odd.txt, preserving their original order. Ignore blank lines. Create both output files even if one has no matching numbers.

# Input (numbers.txt):

# 10
# 7
# 4
# 9
# 0
# -3
# Expected file content (even.txt):

# 10
# 4
# 0
# Expected file content (odd.txt):

# 7
# 9
# -3

f=open("numbers.txt","r",encoding="utf-8")
g=open("even.txt","w",encoding="utf-8")
h=open("odd.txt","w",encoding="utf-8")
for i in f:
    if int(i)%2==0:
        g.write(i)
    else:
        h.write(i)
f.close()
g.close()
h.close()