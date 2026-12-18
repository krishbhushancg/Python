# 15. Generate a Product-wise Sales Report
# Problem statement: Read product prices from products.json and sales records from sales.csv. Calculate the total quantity sold and total revenue for each product appearing in the sales file. Save the result in sales_report.json, including the overall revenue. All sales contain valid product IDs and positive integer quantities.

# Input (products.json):

# {
#     "P101": {"name": "Pen", "price": 10},
#     "P102": {"name": "Notebook", "price": 50}
# }
# Input (sales.csv):

# product_id,quantity
# P101,3
# P102,2
# P101,5
# Expected output (sales_report.json):

# {
#     "products": {
#         "P101": {"name": "Pen", "quantity_sold": 8, "revenue": 80},
#         "P102": {"name": "Notebook", "quantity_sold": 2, "revenue": 100}
#     },
#     "total_revenue": 180
# }


import json
import csv

with open("products.json", "r") as f:
    products = json.load(f)

report = {}
total_revenue = 0

with open("sales.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        pid = row["product_id"]
        qty = int(row["quantity"])

        if pid not in report:
            report[pid] = {
                "name": products[pid]["name"],
                "quantity_sold": 0,
                "revenue": 0
            }

        price = products[pid]["price"]

        report[pid]["quantity_sold"] += qty

        revenue = price * qty

        report[pid]["revenue"] += revenue
        total_revenue += revenue

final_report = {
    "products": report,
    "total_revenue": total_revenue
}

with open("sales_report.json", "w") as f:
    json.dump(final_report, f, indent=4)
