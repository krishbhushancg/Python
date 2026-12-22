# Q15. Restaurant Bill
# Create a menu dictionary of dishes and prices, and an empty order dictionary. Display the menu using items(). Accept dishes and quantities from the user, check each price with get(), print the bill with the grand total and then empty the order using clear().



menu = {
    "pizza": 250,
    "burger": 120,
    "pasta": 180,
    "dosa": 80
}

order = {}

for dish, price in menu.items():
    print(dish, ":", price)


while True:
    dish = input("\nEnter dish (0 to stop): ").lower()

    if dish == "0":
        break

    if dish in menu:
        quantity = int(input("Enter quantity: "))
        order[dish] = quantity
    else:
        print("Invalid dish!")



total = 0

print("\n----- BILL -----")

for dish, quantity in order.items():
    amount = menu[dish] * quantity
    print(dish, "x", quantity, "=", amount)
    total += amount

print("Grand Total:", total)


order.clear()
print("Order cleared:", order)
