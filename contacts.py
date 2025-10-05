contacts = []

# Function to add a new contact
def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    contact = {
        'name': name,
        'phone': phone,
        'email': email,
        'address': address
    }

    contacts.append(contact)
    print("Contact added successfully!")

# Function to view all contacts
def view_contacts():
    if not contacts:
        print("\nNo contacts found.")
        return
    print("\n--- Contact List ---")
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. {contact['name']} - {contact['phone']}")

# Function to search for a contact
def search_contact():
    query = input("\nEnter name or phone number to search: ").strip().lower()
    found = False

    for contact in contacts:
        if query in contact['name'].lower() or query in contact['phone']:
            print("\n--- Contact Found ---")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
            found = True
            break

    if not found:
        print("No contact found with that name or phone number.")

# Function to update a contact
def update_contact():
    query = input("\nEnter the name of the contact to update: ").strip().lower()

    for contact in contacts:
        if query == contact['name'].lower():
            print("\n--- Update Contact ---")
            contact['name'] = input("Enter new name (leave blank to keep current): ") or contact['name']
            contact['phone'] = input("Enter new phone (leave blank to keep current): ") or contact['phone']
            contact['email'] = input("Enter new email (leave blank to keep current): ") or contact['email']
            contact['address'] = input("Enter new address (leave blank to keep current): ") or contact['address']
            print("Contact updated successfully!")
            return

    print("Contact not found.")

# Function to delete a contact
def delete_contact():
    query = input("\nEnter the name of the contact to delete: ").strip().lower()

    for i, contact in enumerate(contacts):
        if query == contact['name'].lower():
            confirm = input(f"Are you sure you want to delete {contact['name']}? (yes/no): ").lower()
            if confirm == 'yes':
                del contacts[i]
                print("Contact deleted successfully!")
            else:
                print("Deletion canceled.")
            return

    print("Contact not found.")

# Display main menu
def display_menu():
    print("\n===== Contact Management System =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

# Main program loop
def main():
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print
            ("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
