# Q8. Employee Salaries
# Create a dictionary of five employees and their salaries. Use items() to print employees earning more than ₹40,000, and count them.

a={"krish":230000,"harsh":21000,"keshav":400000}

for i,j in a.items():
    if j>40000:
        print(i,j)
