# Q6. Search a Product
# Create a dictionary of products and prices. Accept a product name from the user and print its price using get(). Show Product not found if it is not available.

a={"apple":32,"mango":23,"orange":20,"banana":12}

n=input("enter product name: ").strip()

print(a.get(n),"Product not found")