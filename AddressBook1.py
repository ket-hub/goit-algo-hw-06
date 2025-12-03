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
            raise Exception("Incorrect format of phone-number")
        else:
            return super().__init__(value)
        
   
            
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone:Phone):
        self.phones.append(phone)

    def remove_phone(self, phone:Phone):
        self.phones.remove(phone)

    def edit_phone(self, old_phone:Phone, new_phone:Phone):
        if old_phone in self.phones:
            index = self.phones.index(old_phone) 
            self.phones[index] = new_phone
        else:
            raise ValueError(f"Phone {old_phone} not found")
    
    def find_phone(self, phone_value:Phone):
        return next((phone for phone in self.phones if phone == phone_value), None)
     
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(str(phone) for phone in self.phones)}"    

class AddressBook(UserDict):
    # реалізація класу
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name:str):
        return self.data.get(name)      

    def delete(self, name):
        self.data.pop(name)

    def __str__(self):
        contacts = [f"{name}: {Record}" for name, record in self.data.items()]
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
