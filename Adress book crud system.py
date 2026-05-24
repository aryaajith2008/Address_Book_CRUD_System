import json
import os
import re
import sys
import tempfile

DATA_FILE = os.path.join(os.path.dirname(__file__), "contacts.json")


def normalize_name(name: str) -> str:
    return name.strip().title()


def validate_phone(phone: str) -> bool:
    if not phone:
        return False
    if len(re.sub(r"\D", "", phone)) < 7:
        return False
    return bool(re.fullmatch(r"[\d\+\-\(\)\s]+", phone))


def validate_email(email: str) -> bool:
    if not email:
        return False
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))


class AddressBook:
    def __init__(self, data_file: str = DATA_FILE):
        self.data_file = data_file
        self.contacts = self._load_contacts()

    def _load_contacts(self) -> dict:
        if not os.path.exists(self.data_file):
            return {}
        try:
            with open(self.data_file, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            return {normalize_name(name): details for name, details in data.items()}
        except (json.JSONDecodeError, IOError):
            return {}

    def _save_contacts(self) -> None:
        try:
            with open(self.data_file, "w", encoding="utf-8") as handle:
                json.dump(self.contacts, handle, indent=2)
        except IOError:
            print("Warning: could not save contacts.")

    def list_contacts(self) -> list:
        return sorted(self.contacts.items(), key=lambda pair: pair[0])

    def add_contact(self, name: str, phone: str, email: str) -> bool:
        name = normalize_name(name)
        if not name or name in self.contacts:
            return False
        if not validate_phone(phone) or not validate_email(email):
            return False
        self.contacts[name] = {"phone": phone.strip(), "email": email.strip()}
        self._save_contacts()
        return True

    def update_contact(self, name: str, phone: str | None = None, email: str | None = None, new_name: str | None = None) -> bool:
        name = normalize_name(name)
        if name not in self.contacts:
            return False
        if phone is not None and phone.strip():
            if not validate_phone(phone):
                return False
            self.contacts[name]["phone"] = phone.strip()
        if email is not None and email.strip():
            if not validate_email(email):
                return False
            self.contacts[name]["email"] = email.strip()
        if new_name is not None and new_name.strip():
            new_key = normalize_name(new_name)
            if new_key != name and new_key in self.contacts:
                return False
            self.contacts[new_key] = self.contacts.pop(name)
            name = new_key
        self._save_contacts()
        return True

    def delete_contact(self, name: str) -> bool:
        name = normalize_name(name)
        if name not in self.contacts:
            return False
        del self.contacts[name]
        self._save_contacts()
        return True


def prompt_nonempty(prompt_text: str) -> str:
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Value cannot be empty.")


def prompt_validated(prompt_text: str, validator, error_text: str) -> str:
    while True:
        value = input(prompt_text).strip()
        if validator(value):
            return value
        print(error_text)


def display_contacts(address_book: AddressBook) -> None:
    print("\n--- CONTACTS ---")
    contacts = address_book.list_contacts()
    if not contacts:
        print("Address book is empty.")
        return
    for name, details in contacts:
        print(f"{name} | Phone: {details['phone']} | Email: {details['email']}")


def run_menu() -> None:
    address_book = AddressBook()
    while True:
        print("\n--- MENU ---")
        print("1. Add contact")
        print("2. View contacts")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            name = prompt_nonempty("Name to add: ")
            phone = prompt_validated("Phone: ", validate_phone, "Enter a valid phone number.")
            email = prompt_validated("Email: ", validate_email, "Enter a valid email address.")
            if address_book.add_contact(name, phone, email):
                print(f"Added {normalize_name(name)}.")
            else:
                print(f"Error: Could not add contact. Name may already exist.")
        elif choice == "2":
            display_contacts(address_book)
        elif choice == "3":
            name = prompt_nonempty("Name to update: ")
            if normalize_name(name) not in address_book.contacts:
                print(f"Error: {normalize_name(name)} not found.")
                continue
            current = address_book.contacts[normalize_name(name)]
            print(f"Current phone: {current['phone']}")
            print(f"Current email: {current['email']}")
            phone = input("New phone (leave blank to keep current): ").strip()
            email = input("New email (leave blank to keep current): ").strip()
            new_name = input("New name (leave blank to keep current): ").strip()
            if phone == "":
                phone = None
            if email == "":
                email = None
            if new_name == "":
                new_name = None
            if address_book.update_contact(name, phone=phone, email=email, new_name=new_name):
                print(f"Updated {normalize_name(new_name) if new_name else normalize_name(name)}.")
            else:
                print("Error: Update failed. Check values and duplicate names.")
        elif choice == "4":
            name = prompt_nonempty("Name to delete: ")
            if address_book.delete_contact(name):
                print(f"Deleted {normalize_name(name)}.")
            else:
                print(f"Error: {normalize_name(name)} not found.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


def run_self_tests() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, "contacts.json")
        book = AddressBook(data_file=file_path)
        assert book.add_contact("Alice", "+123 4567", "alice@example.com")
        assert book.add_contact("Bob", "123-456-7890", "bob@test.org")
        assert not book.add_contact("Alice", "1234567", "alice2@example.com")
        assert not book.add_contact("", "1234567", "invalid@example.com")
        assert not book.add_contact("Carol", "abc", "carol@example.com")
        assert not book.add_contact("Carol", "1234567", "not-an-email")
        assert book.update_contact("Alice", phone="+321 7654")
        assert book.update_contact("Bob", email="bob@newdomain.com")
        assert book.update_contact("Bob", new_name="Bobby")
        assert book.delete_contact("Alice")
        assert not book.delete_contact("Alice")
        loaded = AddressBook(data_file=file_path)
        assert normalize_name("Bobby") in loaded.contacts
        assert loaded.contacts[normalize_name("Bobby")]["email"] == "bob@newdomain.com"
        assert loaded.contacts[normalize_name("Bobby")]["phone"] == "123-456-7890"
    print("All self-tests passed.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_self_tests()
    else:
        run_menu()