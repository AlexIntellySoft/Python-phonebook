import csv
import os

contacts = []
current_id = 1
FILENAME = "phonebook.csv"

def open_contacts(filename):
    global contacts, current_id
    contacts = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if "id" not in row:
                print("Invalid file format.")
                contacts = []
                current_id = 1
                return
            contacts.append(row)

    if contacts:
        current_id = int(contacts[-1]["id"]) + 1
    else:
        current_id = 1

    print("Contacts loaded.")

def add_contact(name, phone, comment):
    global current_id
    contact = {
        "id": str(current_id),
        "name": name,
        "phone": phone,
        "comment": comment
    }
    contacts.append(contact)
    current_id += 1
    print("Contact added.")

def search_by_name(name):
    found = False
    for contact in contacts:
        if name.lower() in contact["name"].lower():
            print(f'{contact["id"]}: {contact["name"]} | {contact["phone"]} | {contact["comment"]}')
            found = True

    if not found:
        print("No contacts found.")

def save_file(filename):
    if not contacts:
        print("Nothing to save. File not modified.")
        return

    with open(filename, "w", newline="") as file:
        fieldnames = ["id", "name", "phone", "comment"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(contacts)

    print("All changes saved.")


def view_all_contacts():
    if not contacts:
        print("No contacts to display.")
        return

    print("ID | Name | Phone | Comment")
    print("-" * 30)
    for contact in contacts:
        print(f'{contact["id"]} | {contact["name"]} | {contact["phone"]} | {contact["comment"]}')


def delete_contact(contact_id):
    found = False
    for contact in contacts:
        if contact_id == contact["id"]:
            contacts.remove(contact)
            print("Contact deleted.")
            found = True

    if not found:
        print("No contacts found.")


def edit_contact(contact_id):
    found = False
    for contact in contacts:
        if contact_id == contact["id"]:
            name = input("Edited name >> ")
            phone = input("Edited phone >> ")
            comment = input("Edited comment >> ")


            contact["name"] = name
            contact["phone"] = phone
            contact["comment"] = comment
            print("Contact edited successfully.")
            found = True
    if not found:
        print("No contacts found.")


while True:
    print('What would you like to do?')
    print('1. Add Contact')
    print('2. Search Contacts')
    print('3. Delete Contact')
    print('4. Edit Contact')
    print('5. View All Contacts')
    print('6. Open Contacts')
    print('7. Save Contacts')
    print('8. Exit')
    choice = int(input(f'choose something to do (1/2/3/4/5/6/7/8): '))

    if choice == 1:
        input_name = input('Enter your name: ')
        input_phone = input('Enter your phone: ')
        input_comment = input('Enter your comment: ')
        add_contact(input_name, input_phone, input_comment)

    elif choice == 2:
        name_input = input("Enter name to search: ")
        search_by_name(name_input)

    elif choice == 3:
        print("find id by viewing all contacts")
        id_input = input("Enter id to delete: ")
        delete_contact(id_input)

    elif choice == 4:
        input_id = input("Enter id to edit: ")
        edit_contact(input_id)
        
    elif choice == 5:
        view_all_contacts()

    elif choice == 6:
        open_contacts(FILENAME)

    elif choice == 7:
        save_file(FILENAME)

    elif choice == 8:
        print('Exiting...')
        break