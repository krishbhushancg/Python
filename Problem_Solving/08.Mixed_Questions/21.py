# 21. Find common hobbies
# Read two lines of lowercase, single-word hobbies, one line per person. Use sets to count how many different hobbies they share.

# Input

# chess music cricket
# music dance chess chess
# Output

# Shared hobbies = 2


a={"chess", "music" ,"cricket"}
b={"music" ,"dance" ,"chess", "chess"}

print("shared hobbies",len(a.intersection(b)))