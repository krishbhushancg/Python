# 14. Cheapest ticket
# Read a list of ticket prices in whole rupees. Print the lowest price and how many tickets have that price.

# Input

# 150 120 180 120 160
# Output

# Lowest price = 120
# Tickets = 2

a=[150,120,180,120,160]

min=min(a)

print("lowest price",min)
print("tickets",a.count(min))
    