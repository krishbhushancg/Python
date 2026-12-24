# 19. Check a seat number
# Read booked seat numbers into a set. Read a seat number on the next line. Print Booked if it is present or Available otherwise.

# Input

# 5 9 12 15
# 9
# Output

# Booked

a={5 ,9 ,12 ,15 ,9}

b=9

if b in a:
    print("booked")
else:
    print("not booked")