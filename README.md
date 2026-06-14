# Contact Management System

## Project Description

This project was created as part of Week 3: Functions & Dictionaries.

The Contact Management System is a Python application that allows users to manage contacts efficiently using dictionaries and functions. The system supports adding, searching, updating, deleting, and displaying contacts while maintaining data persistence through JSON file storage.

---

# Project Objectives

The objectives of this project are:

- Learn and implement Python functions
- Work with dictionaries for structured data storage
- Practice file handling using JSON
- Implement CRUD operations
- Validate user input
- Use string methods for formatting
- Create a menu-driven application
- Handle errors gracefully

---

# What I Learned

## Functions

Learned how to create reusable functions using the `def` keyword.

## Dictionaries

Learned how to store and retrieve structured data using key-value pairs.

## String Methods

Used methods such as:

- `.strip()`
- `.title()`
- `.lower()`

for formatting and cleaning user input.

## File Operations

Learned how to save and load data using JSON files.

## Input Validation

Implemented phone number and email validation.

## Error Handling

Handled invalid user inputs and missing data safely.

---

# Features

✅ Add New Contacts

✅ Search Contacts (Partial Matching)

✅ Update Existing Contacts

✅ Delete Contacts

✅ View All Contacts

✅ Save Contacts to JSON

✅ Load Contacts Automatically

✅ Contact Statistics

✅ Phone Number Validation

✅ Email Validation

✅ Menu Driven Interface

✅ Error Handling

---

# Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub
- JSON

---

# Project Structure

```text
week3-contact-manager/
│
├── contacts_manager.py
├── contacts_data.json
├── test_contacts.py
├── README.md
├── requirements.txt
├── screenshots/
└── .gitignore
```

---

# Data Structure

```python
contacts = {
    "Aryan": {
        "phone": "6207600462",
        "email": "aryankumarkashyap6@gmail.com",
        "group": "Work"
    }
}
```

---

# How to Run This Program

## Prerequisites

- Python 3 installed
- Visual Studio Code (optional)

## Steps

Open terminal:

```bash
cd week3-contact-manager
```

Run the application:

```bash
python contacts_manager.py
```

Run tests:

```bash
python test_contacts.py
```

---

# Menu System

```text
==================================================
      CONTACT MANAGEMENT SYSTEM
==================================================

1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Statistics
7. Exit
```

---

# Technical Requirements Completed

## Requirement 1

Use dictionaries to store contact information.

Completed successfully.

---

## Requirement 2

Create separate functions for each operation.

Functions created:

- add_contact()
- search_contact()
- update_contact()
- delete_contact()
- display_contacts()
- statistics()
- load_contacts()
- save_contacts()

---

## Requirement 3

Implement input validation.

Completed for:

- Phone numbers
- Email addresses
- Contact names

---

## Requirement 4

Use string methods.

Completed using:

- .strip()
- .title()
- .lower()

---

## Requirement 5

Implement search functionality with partial matching.

Completed successfully.

---

## Requirement 6

Implement file persistence.

Completed using:

- JSON file storage
- Automatic save
- Automatic load

---

## Requirement 7

Create user-friendly menu system.

Completed successfully.

---

## Requirement 8

Handle errors and edge cases.

Completed successfully.

---

# Sample Output

```text
--- SEARCH CONTACT ---

Enter Name: aryan

Name : Aryan
Phone: 6207600462
Email: aryankumarkashyap6@gmail.com
Group: Work
```

---

# Testing

## Test Case 1

### Add Contact

Input:

Name: Aryan

Phone: 6207600462

Email: [aryankumarkashyap6@gmail.com](mailto:aryankumarkashyap6@gmail.com)

Expected Result:

Contact added successfully.

---

## Test Case 2

### Search Contact

Input:

aryan

Expected Result:

Displays Aryan contact information.

---

## Test Case 3

### Invalid Phone Number

Input:

123

Expected Result:

Displays:

Invalid phone number!

---

## Test Case 4

### Invalid Email

Input:

abc

Expected Result:

Displays:

Invalid email format!

---

## Test Case 5

### Delete Contact

Input:

Aryan

Expected Result:

Contact removed successfully.

---

# Screenshots

## Add Contact Screenshot

![Add Contact](output1.png)

## Search/View Contact Screenshot

![Search Contact](output2.png)

## Validation Screenshot

![Validation](validation.png)

---

# Challenges & Solutions

## Challenge

Handling duplicate contact names.

### Solution

Added checks before creating new contacts.

---

## Challenge

Validating phone numbers.

### Solution

Used regular expressions and validation functions.

---

## Challenge

Saving data permanently.

### Solution

Implemented JSON file storage with automatic save/load functionality.

---

# Conclusion

This project helped me gain practical experience with Python functions, dictionaries, string methods, file handling, and data validation.

The Contact Management System strengthened my understanding of structured programming and demonstrated how multiple Python concepts can be combined to build a complete real-world application.
