# Create a dictionary of products and their stock quantities. Use items() to print the products with stock below 10. Then find the total stock using values().

a={"food":30,"toys":40,"bats":1}

for i,j in a.items():
    if j<10:
        print(i,j)

print(sum(a.values()))
