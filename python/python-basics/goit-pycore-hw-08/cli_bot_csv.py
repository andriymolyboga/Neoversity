from datetime import datetime, date, timedelta
import csv
from pathlib import Path

# =========================
# КЛАСИ ПОЛІВ
# =========================

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        # Перевіряємо, що номер складається рівно з 10 цифр
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain 10 digits")

        super().__init__(value)


class Birthday(Field):
    def __init__(self, value):
        try:
            # Перетворюємо рядок DD.MM.YYYY у datetime
            value = datetime.strptime(value, "%d.%m.%Y")

        except ValueError:
            raise ValueError(
                "Invalid date format. Use DD.MM.YYYY"
            )

        super().__init__(value)

    def __str__(self):
        # Щоб дата красиво виводилась
        return self.value.strftime("%d.%m.%Y")


# =========================
# RECORD
# =========================

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        phone_to_remove = self.find_phone(phone)

        if phone_to_remove:
            self.phones.remove(phone_to_remove)
        else:
            raise ValueError("Phone not found")

    def edit_phone(self, old_phone, new_phone):
        phone_to_edit = self.find_phone(old_phone)

        if phone_to_edit:
            # Phone(new_phone) також перевірить правильність номера
            phone_to_edit.value = Phone(new_phone).value
        else:
            raise ValueError("Phone not found")

    def find_phone(self, phone):
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj

        return None

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = "; ".join(str(phone) for phone in self.phones)

        birthday = "Not set"

        if self.birthday:
            birthday = str(self.birthday)

        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones}, "
            f"birthday: {birthday}"
        )


# =========================
# ADDRESS BOOK
# =========================

class AddressBook(dict):

    def add_record(self, record):
        self[record.name.value] = record

    def find(self, name):
        return self.get(name)

    def delete(self, name):
        if name in self:
            del self[name]
        else:
            raise KeyError("Contact not found")

    def get_upcoming_birthdays(self):
        upcoming_birthdays = []

        today = date.today()

        # Кінець періоду — через 7 днів
        next_week = today + timedelta(days=7)

        for record in self.values():

            # Якщо день народження не встановлений — пропускаємо
            if record.birthday is None:
                continue

            birthday = record.birthday.value.date()

            # День народження в поточному році
            birthday_this_year = birthday.replace(year=today.year)

            # Якщо день народження вже минув цього року,
            # беремо наступний рік
            if birthday_this_year < today:
                birthday_this_year = birthday.replace(
                    year=today.year + 1
                )

            # Перевіряємо, чи потрапляє день народження
            # у наступні 7 днів
            if today <= birthday_this_year <= next_week:

                congratulation_date = birthday_this_year

                # Якщо день народження в суботу
                if congratulation_date.weekday() == 5:
                    congratulation_date += timedelta(days=2)

                # Якщо в неділю
                elif congratulation_date.weekday() == 6:
                    congratulation_date += timedelta(days=1)

                upcoming_birthdays.append({
                    "name": record.name.value,
                    "congratulation_date":
                        congratulation_date.strftime("%d.%m.%Y")
                })

        return upcoming_birthdays

# =========================
# ЗБЕРЕЖЕННЯ АДРЕСНОЇ КНИГИ
# =========================

DATA_FILE = Path(__file__).parent / "addressbook.csv"


def save_data(book, filename=DATA_FILE):

    with open(filename, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        # Заголовки таблиці
        writer.writerow(["name", "phones", "birthday"])

        for record in book.values():

            phones = ";".join(
                phone.value for phone in record.phones
            )

            birthday = ""

            if record.birthday:
                birthday = record.birthday.value.strftime("%d.%m.%Y")

            writer.writerow([
                record.name.value,
                phones,
                birthday
            ])

def load_data(filename=DATA_FILE):

    book = AddressBook()

    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:

            reader = csv.DictReader(f)

            for row in reader:

                record = Record(row["name"])

                # Відновлюємо телефони
                if row["phones"]:
                    for phone in row["phones"].split(";"):
                        record.add_phone(phone)

                # Відновлюємо день народження
                if row["birthday"]:
                    record.add_birthday(row["birthday"])

                book.add_record(record)

    except FileNotFoundError:
        return AddressBook()

    return book

# =========================
# ДЕКОРАТОР ОБРОБКИ ПОМИЛОК
# =========================

def input_error(func):

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as error:
            return str(error)

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Give me name and phone please."

    return inner


# =========================
# ОБРОБНИКИ КОМАНД
# =========================

@input_error
def add_contact(args, book: AddressBook):

    name, phone, *_ = args

    record = book.find(name)

    message = "Contact updated."

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."

    if phone:
        record.add_phone(phone)

    return message


@input_error
def change_contact(args, book: AddressBook):

    name, old_phone, new_phone = args

    record = book.find(name)

    if record is None:
        raise KeyError

    record.edit_phone(old_phone, new_phone)

    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):

    name = args[0]

    record = book.find(name)

    if record is None:
        raise KeyError

    return "; ".join(
        str(phone) for phone in record.phones
    )


@input_error
def show_all(book: AddressBook):

    if not book:
        return "Address book is empty."

    return "\n".join(
        str(record) for record in book.values()
    )


@input_error
def add_birthday(args, book: AddressBook):

    name, birthday = args

    record = book.find(name)

    if record is None:
        raise KeyError

    record.add_birthday(birthday)

    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):

    name = args[0]

    record = book.find(name)

    if record is None:
        raise KeyError

    if record.birthday is None:
        return "Birthday is not set."

    return str(record.birthday)


@input_error
def birthdays(args, book: AddressBook):

    upcoming_birthdays = book.get_upcoming_birthdays()

    if not upcoming_birthdays:
        return "No upcoming birthdays."

    result = []

    for user in upcoming_birthdays:

        result.append(
            f"{user['name']}: "
            f"{user['congratulation_date']}"
        )

    return "\n".join(result)


# =========================
# РОЗБІР КОМАНДИ
# =========================

def parse_input(user_input):

    parts = user_input.split()

    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]

    return command, args


# =========================
# MAIN
# =========================

def main():

    book = load_data()

    print("Welcome to the assistant bot!")

    while True:

        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()