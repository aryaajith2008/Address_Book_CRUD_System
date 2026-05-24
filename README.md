# Address Book CRUD System

## Overview

This is a simple command-line address book application written in Python. It demonstrates the basic CRUD operations:
- Create a contact
- Read all contacts
- Update an existing contact
- Delete a contact

The app stores contact data in memory using a Python dictionary.

## Features

- Add new contacts with name, phone, and email
- View all saved contacts
- Update phone and email for an existing contact
- Delete contacts from the address book
- Simple menu-based interface

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run the script:
   ```bash
   python "Adress book crud system.py"
   ```
4. Choose an option from the menu and follow the prompts.

## Notes

- Contacts are stored only while the program is running.
- When the program exits, all contact data is lost.
- The current script uses the contact name as the key, so duplicate names are not allowed.

## File

- `Adress book crud system.py` - the main Python script for the address book CLI application.

## Suggested Improvements

- Add persistent storage (for example, JSON or CSV file saving/loading)
- Validate phone numbers and email addresses
- Allow renaming contacts
- Improve the user interface and display formatting
