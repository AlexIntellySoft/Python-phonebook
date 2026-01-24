def print_message(message):
    # Функция для вывода сообщения на экран
    if message != "":
        return print(message)
    return None


def input_message(message):
    # Функция для ввода данных от пользователя
    if message != "":
        return input(message)
    return None


def show_menu():
    # Функция для отображения главного меню и выбора действия
    print("What would you like to do?")
    print("1. Add Contact")
    print("2. Search Contacts")
    print("3. Delete Contact")
    print("4. Edit Contact")
    print("5. View All Contacts")
    print("6. Open Contacts")
    print("7. Save Contacts")
    print("8. Exit")
    print("Open contacts to keep working with your previous contacts")

    return int(
        input("choose something to do (1/2/3/4/5/6/7/8): ")
    )
