# 2. Create a CSV File
# Problem statement: Write the given product records into products.csv, including the header.

# Input:

# products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
# Expected output (products.csv):

# name,price
# Pen,10
# Notebook,50
# Pencil,5


import csv

with open('products.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    products = [["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
    writer.writerows(products)