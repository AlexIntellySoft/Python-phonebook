import csv


class Phonebook:
    def __init__(self):
        # Инициализация списка контактов и текущего ID
        self.contacts = []
        self.current_id = 1

    def get_all_contacts(self):
        # Возвращает все контакты
        return self.contacts

    def add_contact(self, name, phone, comment):
        # Добавляет новый контакт
        contact = {
            "id": str(self.current_id),
            "name": name,
            "phone": phone,
            "comment": comment,
        }
        if contact["name"].strip() != "" and contact["phone"].strip() != "":
            if len(contact["name"]) > 100 or len(contact["phone"]) > 20:
                return False
            self.current_id += 1
            self.contacts.append(contact)
            return True
        return False

    def delete_contact(self, contact_id):
        # Удаляет контакт по ID
        for contact in self.contacts:
            if contact_id == contact["id"]:
                self.contacts.remove(contact)
                return True
        return False

    def view_all_contacts(self):
        # Проверяет, есть ли контакты
        return bool(self.contacts)

    def open_contacts(self, filename):
        # Загружает контакты из CSV файла
        self.contacts = []

        with open(filename, newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if "id" not in row:
                    self.contacts = []
                    self.current_id = 1
                    return False
                self.contacts.append(row)

        if self.contacts:
            self.current_id = int(self.contacts[-1]["id"]) + 1
        else:
            self.current_id = 1

        return True

    def search_by_name(self, name):
        # Ищет контакты по имени
        results = []
        for contact in self.contacts:
            if name.lower() in contact["name"].lower():
                results.append(contact)
        return results

    def edit_contact(self, contact_id, name, phone, comment):
        # Редактирует контакт по ID
        for contact in self.contacts:
            if contact_id == contact["id"]:
                contact["name"] = name
                contact["phone"] = phone
                contact["comment"] = comment
                return True
        return False

    def save_file(self, filename):
        # Сохраняет все контакты в CSV файл
        if not self.contacts:
            return False

        with open(filename, "w", newline="") as file:
            fieldnames = ["id", "name", "phone", "comment"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.contacts)

        return True


