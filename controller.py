from model import Phonebook
import view

FILENAME = "phonebook.csv"
phonebook = Phonebook()  # Создаем объект телефонной книги


def add_contact_controller():
    # Контроллер для добавления контакта
    name = view.input_message("Enter your name: ")
    phone = view.input_message("Enter your phone number: ")
    comment = view.input_message("Enter your comment: ")

    if phonebook.add_contact(name, phone, comment):
        view.print_message("Contact added successfully!")
    else:
        view.print_message("Invalid properties contact not added!")


def delete_contact_controller():
    # Контроллер для удаления контакта по ID
    view.print_message("find id by viewing all contacts")
    id_input = view.input_message("Enter id to delete: ")
    if phonebook.delete_contact(id_input):
        view.print_message("Contact deleted successfully!")
    else:
        view.print_message("Contact not found, try again")


def view_all_contacts_controller():
    # Контроллер для просмотра всех контактов
    contacts = phonebook.get_all_contacts()

    if not contacts:
        view.print_message("No contacts found")
        return

    view.print_message("ID | Name | Phone | Comment")
    view.print_message("-" * 30)

    for contact in contacts:
        view.print_message(
            f'{contact["id"]} | {contact["name"]} | {contact["phone"]} | {contact["comment"]}'
        )


def search_by_name_controller():
    # Контроллер для поиска контакта по имени
    name_input = view.input_message("Enter name to search: ")
    results = phonebook.search_by_name(name_input)

    if not results:
        view.print_message("No contacts found")
        return False

    for c in results:
        view.print_message(
            f'{c["id"]}: {c["name"]} | {c["phone"]} | {c["comment"]}'
        )
    return True



def edit_contact_controller():
    # Контроллер для редактирования контакта
    input_id = view.input_message("Enter id to edit: ")
    edited_name = view.input_message("Edited Name: ")
    edited_phone = view.input_message("Edited Phone: ")
    edited_comment = view.input_message("Edited Comment: ")

    if phonebook.edit_contact(input_id, edited_name, edited_phone, edited_comment):
        view.print_message("Contact Updated")
    else:
        view.print_message("Contact not found, try again")


def open_contacts_controller():
    # Контроллер для открытия контактов из файла
    if phonebook.open_contacts(FILENAME):
        view.print_message("Contacts Opened")
        return
    view.print_message("No contacts opened")


def save_file_controller():
    # Контроллер для сохранения контактов в файл
    if phonebook.save_file(FILENAME):
        view.print_message("File Saved")
        return
    view.print_message("File Not Saved")

def main():
    running = True

    # Главный цикл программы
    while running:
        choice = view.show_menu()

        if choice == 1:
            add_contact_controller()
        elif choice == 2:
            search_by_name_controller()
        elif choice == 3:
            delete_contact_controller()
        elif choice == 4:
            edit_contact_controller()
        elif choice == 5:
            view_all_contacts_controller()
        elif choice == 6:
            open_contacts_controller()
        elif choice == 7:
            save_file_controller()
        elif choice == 8:
            view.print_message("Exiting...")
            running = False

if __name__ == "__main__":
    main()
