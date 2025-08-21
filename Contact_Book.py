import json
import os

# File name to save contacts
file_name = "contacts.json"

# Load contacts from file (if available)
if os.path.exists(file_name):
    with open(file_name, "r") as f:
        contacts = json.load(f)
else:
    contacts = {}

while True:
    print("\n Contact Book")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input(" Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email (optional): ")
        contacts[name] = {"phone": phone, "email": email}
        print(f" Contact '{name}' added!")

    elif choice == "2":
        if not contacts:
            print("No contacts yet!")
        else:
            for name, info in contacts.items():
                print(f"Name: {name} | Phone: {info['phone']} | Email: {info['email']}")

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print(f"Found: {name} | Phone: {contacts[name]['phone']} | Email: {contacts[name]['email']}")
        else:
            print(" Contact not found.")

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print(f"🗑️ Contact '{name}' deleted.")
        else:
            print(" Contact not found.")

    elif choice == "5":
        # Save contacts before exiting
        with open(file_name, "w") as f:
            json.dump(contacts, f, indent=4)
        print(" Goodbye! Contacts saved.")
        break

    else:
        print(" Invalid choice, try again.")
