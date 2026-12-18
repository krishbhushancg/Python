# 10. Update a JSON Record
# Problem statement: Read inventory.json, accept a product ID and new quantity, update the matching product and save the complete list back to the same file. If the ID does not exist, print Product not found and leave the file unchanged. IDs are unique and quantities are non-negative integers.

# Input (inventory.json):

# [
#     {"id": 101, "name": "Pen", "quantity": 20},
#     {"id": 102, "name": "Book", "quantity": 10}
# ]
# User input:

# 102
# 15
# Expected output (inventory.json):

# [
#     {"id": 101, "name": "Pen", "quantity": 20},
#     {"id": 102, "name": "Book", "quantity": 15}
# ]



import json

with open("inventory.json", "r") as f:
    data = json.load(f)

pid = int(input("Enter product ID: "))
qty = int(input("Enter new quantity: "))

found = False

for product in data:
    if product["id"] == pid:
        product["quantity"] = qty
        found = True
        break

if found:
    with open("inventory.json", "w") as f:
        json.dump(data, f, indent=4)

    print("Product updated successfully")

else:
    print("Product not found")
