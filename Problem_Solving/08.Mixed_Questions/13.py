# 13. Busiest day
# Read the number of visitors for each day. Print the largest visitor count and the number of days that reached it.

# Input

# 18 24 21 24 19 24
# Output

# Most visitors = 24
# Days = 3

a=[18 ,24 ,21 ,24 ,19 ,24]

high=a.count(a[0])

for i in a:
    if a.count(i)>high:
        high=i

print("most visitors",high)
print("days",a.count(high))