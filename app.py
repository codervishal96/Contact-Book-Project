''' CONTACT BOOK - A SIMPLE CONTACT BOOK APPLICATION '''
# key = name
# value = phone number

contacts = {}
def contact_book():
    print("Welcome to the Contact Book!")
    name = input("Enter your name:").strip()
    if not name:
        print("Name cannot be empty. Please try again.")
        return
    if name in contacts:
        print(f"{name} already exists in the contact book.")
        return

    phone_number = input("Enter your phone number: ").strip()
    if not phone_number.isdigit() or len(phone_number) < 7 :
        print("Invalid phone number. Please enter a valid 10-digit phone number.")
        return
    contacts[name] = phone_number
    print(f"Contact{name} added successfully!")


def display_contacts():
    if not contacts:
        print("No contacts found.")
        return
    print("All Contacts:")
    for i,(name, phone_number) in enumerate(contacts.items(), start=1):
        print(f"{i}.Name: {name} : Phone Number: {phone_number}")

def search_contacts():
    query = input("Enter the name to search:").strip().lower()
    found = False
    for name, phone_number in contacts.items():
        if query in name.lower():
            print(f"{name} : {phone_number}")
        found = True
    if not found:
        print("No contacts found with that name.")


def update_contacts():
           name = input("Enter the name to update:").strip()
           if name not in contacts:
            print("Contacts Not Found!")
            return
           number = input("Enter the new Phone Number:").strip()
           if not number.isdigit() or len(number) < 7:
               print("Please enter a valid phone number.")
               return
           contacts[name] = number
           print(f"Contact {name} update Successfully!")
           
def delete_contacts():
    name = input("Enter the name to delete:").strip()
    if name not in contacts:
        print("Contact Not Found!")
        del contacts[name]
        print(f'Contact {name} deleted successfully!')
    else:
        print("Contact Not Found!")


def main():
    while True:
        print("\nContact Book Menu:")
        print("1. Add Contacts")
        print("2. Display Contacts")
        print("3. Search Contacts")
        print("4. Update Contacts")
        print("5. Delete Contacts")
        print("6. Exit") 

        choice = input("Enter your choice (1-6): ").strip()
        if choice == '1':
            contact_book()
        elif choice == '2':
            display_contacts()
        elif choice == '3':
            search_contacts()
        elif choice == '4':
            update_contacts()
        elif choice == '5':
            delete_contacts()
        elif choice == '6':
            print("Exiting the Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again!.")

if __name__ == "__main__":
    main()
