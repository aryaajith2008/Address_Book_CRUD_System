address_book = {}

def add_contact():
    """Adds a contact (Create)."""
    name = input("\nName to add: ").strip().title()
    if name in address_book:
        print(f"Error: {name} already exists.")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address_book[name] = {'phone': phone, 'email': email}
    print(f"Added {name}.")

def view_all_contacts():
    """Views all contacts (Read)."""
    print("\n--- CONTACTS ---")
    if not address_book:
        print("Address book is empty.")
        return
    for name, details in address_book.items():
        print(f"{name} | Phone: {details['phone']} | Email: {details['email']}")

def update_contact():
    """Updates a contact (Update)."""
    name = input("\nName to update: ").strip().title()
    if name not in address_book:
        print(f"Error: {name} not found.")
        return
    
    # Prompt for new data, allows user to skip fields
    new_phone = input(f"New Phone (Current: {address_book[name]['phone']}): ").strip()
    new_email = input(f"New Email (Current: {address_book[name]['email']}): ").strip()
    
    if new_phone: address_book[name]['phone'] = new_phone
    if new_email: address_book[name]['email'] = new_email
    print(f"Updated {name}.")

def delete_contact():
    """Deletes a contact (Delete)."""
    name = input("\nName to delete: ").strip().title()
    if name in address_book:
        del address_book[name]
        print(f"Deleted {name}.")
    else:
        print(f"Error: {name} not found.")

def main_menu():
    """Main program loop."""
    while True:
        print("\n--- MENU ---")
        print("1. Add | 2. View | 3. Update | 4. Delete | 5. Exit")
        choice = input("Enter choice: ").strip()
        
        if choice == '1': add_contact()
        elif choice == '2': view_all_contacts()
        elif choice == '3': update_contact()
        elif choice == '4': delete_contact()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main_menu()