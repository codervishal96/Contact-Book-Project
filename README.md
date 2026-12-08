# Contact Book

A simple console-based contact book built with Python. It uses a **dictionary** to store contacts, where the **name is the key** and the **contact number is the value**.

## Features

- Add a new contact
- View all contacts (sorted alphabetically)
- Search contacts by name (partial, case-insensitive)
- Update an existing contact's number
- Delete a contact
- Input validation (empty names, duplicate names, invalid numbers)

## Requirements

- Python 3.6 or higher
- No external libraries needed

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/contact-book.git
   cd contact-book
   ```
2. Run the program:
   ```bash
   python contact_book.py
   ```

## Usage

```
===== CONTACT BOOK =====
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
Choose an option (1-6):
```

Example:

```
Choose an option (1-6): 1
Enter name: Rahul
Enter contact number: 9876543210
Contact 'Rahul' added.
```

## How It Works

Contacts are stored in a Python dictionary:

```python
contacts = {
    "Rahul": "9876543210",
    "Priya": "9123456780"
}
```

| Operation | Code used                    |
|-----------|------------------------------|
| Add       | `contacts[name] = number`    |
| View      | `contacts.items()`           |
| Update    | `contacts[name] = new_number`|
| Delete    | `del contacts[name]`         |

## Limitations

- Contacts are stored in memory only, so they are lost when the program closes.
- Names must be unique because dictionary keys cannot repeat.

## Future Improvements

- Save and load contacts using a JSON file
- Support multiple numbers per contact
- Add email and address fields
- Build a GUI version

## Concepts Practiced

- Python dictionaries
- Functions
- Loops and conditionals
- String methods (`strip()`, `lower()`)
- User input validation

## License

This project is open source and free to use for learning.
