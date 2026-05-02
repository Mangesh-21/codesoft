contacts = []

def add_contact():
    print("\nAdd Contact")
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact added!\n")


def view_contacts():
    print("\nContact List:")
    if not contacts:
        print("No contacts found.\n")
        return

    for i, c in enumerate(contacts):
        print(f"{i+1}. {c['name']} - {c['phone']}")
    print()


def search_contact():
    search = input("\nEnter name or phone to search: ")

    found = False
    for c in contacts:
        if search.lower() in c["name"].lower() or search in c["phone"]:
            print(f"\nName: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}\n")
            found = True

    if not found:
        print("Contact not found.\n")


def update_contact():
    view_contacts()
    try:
        index = int(input("Enter contact number to update: ")) - 1
        c = contacts[index]

        print("Leave blank to keep old value")

        name = input(f"New name ({c['name']}): ")
        phone = input(f"New phone ({c['phone']}): ")
        email = input(f"New email ({c['email']}): ")
        address = input(f"New address ({c['address']}): ")

        if name:
            c["name"] = name
        if phone:
            c["phone"] = phone
        if email:
            c["email"] = email
        if address:
            c["address"] = address

        print("Contact updated!\n")

    except:
        print("Invalid choice!\n")


def delete_contact():
    view_contacts()
    try:
        index = int(input("Enter contact number to delete: ")) - 1
        contacts.pop(index)
        print("Contact deleted!\n")
    except:
        print("Invalid choice!\n")


while True:
    print("===== Contact Manager =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\n")