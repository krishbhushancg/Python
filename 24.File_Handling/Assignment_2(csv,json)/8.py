# 8. Search for a Product in a CSV File
# Problem statement: Accept a product name and search products.csv without considering letter case. Display its price. Print Product not found if no match exists. Product names are unique.

# Input (products.csv):

# name,price
# Pen,10
# Notebook,50
# Bag,500
# User input:

# notebook
# Expected output:

# Notebook: 50

import csv
n=input("enter product name: ").lower()


with open("./product.csv","r",encoding="utf-8",newline="") as f:
    reader=csv.DictReader(f)

    flag=False
    for row in reader:
        if row["name"].lower()==n:
            print(row["name"],":",row["price"])
            found=True

    if flag==False:
        print("Product not found")
