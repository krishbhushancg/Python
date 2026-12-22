# Q10. Total Revenue Using Two Dictionaries
# Given:

# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# Calculate the revenue of each product and the total revenue of all products.

price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
a={}
for i,j in price.items():
    for k,l in quantity_sold.items():
        if price[i]==price[k]:
            a[i]=j*l

for i,j in a.items():
    print(f"revenue of {i}=> ₹{j}")

print("total revenue",sum(a.values()))