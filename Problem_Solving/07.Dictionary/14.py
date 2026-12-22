# Q14. Phone Book
# Write a menu-driven program with these options: search a contact using get(), show all names using keys(), show all contacts using items(), delete all contacts using clear() and exit.


contacts = {
    "Aisha": "9876543210",
    "Rahul": "8765432109",
    "Meena": "7654321098"
}

while True:
    print("\n1. Search a contact")
    print("2. Show all names")
    print("3. Show all contacts")
    print("4. Delete all contacts")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter name to search: ").lower().strip()
        print(contacts.get(name, "Contact not found"))

    elif choice == 2:
        print(contacts.keys())

    elif choice == 3:
        for name, number in contacts.items():
            print(name, ":", number)

    elif choice == 4:
        contacts.clear()
        print("All contacts deleted")

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice")
