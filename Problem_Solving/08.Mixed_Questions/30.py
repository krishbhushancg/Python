# 30. Count votes
# Read candidate names, one per vote, on the first line. Build a dictionary of vote counts. Read a candidate name on the next line. Print their vote count, including 0 if absent.

# Input

# Asha Ravi Asha Mira Ravi Asha
# Ravi
# Output

# Votes = 2

a=["Asha", "Ravi", "Asha" ,"Mira", "Ravi" ,"Asha"]

c={}

for i in a:
    c[i]=a.count(i)
    
d="Ravi"

print("votes",c.get(d))