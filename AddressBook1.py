from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass               

class Phone(Field):
    def __init__(self, value):
        if not value.isdigit():
            raise ValueError("Phone must contain only digits")
        if len(value) != 10:
            raise ValueError("Incorrect format of phone-number")
        else:
            super().__init__(value)
        
   
            
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        phone_object = self.find_phone(phone)
        if phone_object in self.phones:
            self.phones.remove(phone_object)
        else:
            raise ValueError(f"Phone {phone} not found")

    def edit_phone(self, old_phone, new_phone):
        phone_object = self.find_phone(old_phone)
        if phone_object in self.phones:
            index = self.phones.index(phone_object)
            self.phones[index] = Phone(new_phone)
        else:
            raise ValueError(f"Phone {phone} not found")

    def find_phone(self, phone_value):
        return next((phone_object for phone_object in self.phones if phone_object.value == phone_value), None)

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(str(phone) for phone in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name):
        self.data.pop(name, None)

    def __str__(self):
        contacts = [str(record) for record in self.data.values()]
        return "Addressbook:\n" + "\n".join(contacts)







# Створення нової адресної книги
book = AddressBook()

    # Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
book.add_record(john_record)

    # Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

    # Виведення всіх записів у книзі
     
print(book)

    # Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

    # Видалення запису Jane
book.delete("Jane")
