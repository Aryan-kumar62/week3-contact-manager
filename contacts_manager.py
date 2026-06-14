# ==================================================
# Contact Management System
# Author: Aryan Kumar
# Week 3 Project
# ==================================================

import os
import json
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "contacts_data.json")


# -----------------------------
# File Operations
# -----------------------------

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# -----------------------------
# Validation Functions
# -----------------------------

def validate_phone(phone):
    phone = phone.strip()

    if re.fullmatch(r"\d{10}", phone):
        return True

    return False


def validate_email(email):
    if email == "":
        return True

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


# -----------------------------
# Add Contact
# -----------------------------

def add_contact(contacts):

    print("\n--- ADD CONTACT ---")

    name = input("Enter Name: ").strip().title()

    if name == "":
        print("Name cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ").strip()

    if not validate_phone(phone):
        print("Invalid phone number!")
        return

    email = input("Enter Email (optional): ").strip()

    if not validate_email(email):
        print("Invalid email format!")
        return

    group = input("Enter Group (Friends/Family/Work): ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "group": group
    }

    save_contacts(contacts)

    print("✅ Contact Added Successfully!")


# -----------------------------
# Search Contact
# -----------------------------

def search_contact(contacts):

    print("\n--- SEARCH CONTACT ---")

    keyword = input("Enter Name: ").lower()

    found = False

    for name, details in contacts.items():

        if keyword in name.lower():

            print("\nName :", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Group:", details["group"])

            found = True

    if not found:
        print("No matching contact found.")


# -----------------------------
# Update Contact
# -----------------------------

def update_contact(contacts):

    print("\n--- UPDATE CONTACT ---")

    name = input("Enter Contact Name: ").title()

    if name not in contacts:
        print("Contact not found!")
        return

    phone = input("New Phone Number: ").strip()

    if validate_phone(phone):
        contacts[name]["phone"] = phone

    email = input("New Email: ").strip()

    if validate_email(email):
        contacts[name]["email"] = email

    save_contacts(contacts)

    print("✅ Contact Updated Successfully!")


# -----------------------------
# Delete Contact
# -----------------------------

def delete_contact(contacts):

    print("\n--- DELETE CONTACT ---")

    name = input("Enter Contact Name: ").title()

    if name not in contacts:
        print("Contact not found!")
        return

    confirm = input(
        f"Delete {name}? (y/n): "
    ).lower()

    if confirm == "y":

        del contacts[name]

        save_contacts(contacts)

        print("✅ Contact Deleted")


# -----------------------------
# View Contacts
# -----------------------------

def display_contacts(contacts):

    print("\n--- ALL CONTACTS ---")

    if len(contacts) == 0:
        print("No contacts available.")
        return

    for name, details in contacts.items():

        print("-" * 40)

        print(f"Name  : {name}")
        print(f"Phone : {details['phone']}")
        print(f"Email : {details['email']}")
        print(f"Group : {details['group']}")

    print("-" * 40)


# -----------------------------
# Statistics
# -----------------------------

def statistics(contacts):

    print("\n--- CONTACT STATISTICS ---")

    print(f"Total Contacts: {len(contacts)}")

    groups = {}

    for contact in contacts.values():

        group = contact["group"]

        groups[group] = groups.get(group, 0) + 1

    for group, count in groups.items():

        print(f"{group}: {count}")


# -----------------------------
# Main Menu
# -----------------------------

def main():

    contacts = load_contacts()

    while True:

        print("\n" + "=" * 50)
        print("CONTACT MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Statistics")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            search_contact(contacts)

        elif choice == "3":
            update_contact(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            display_contacts(contacts)

        elif choice == "6":
            statistics(contacts)

        elif choice == "7":
            print("\nThank you for using Contact Manager!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()