import json

class Contact:
    def __init__(self, name, email, phone):
        self.name = name
        self.phone = phone
        self.email = email

    def display(self):
        print("\n---Contact Details---")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }
class ContactBook:
    def __init__(self):
        self.contacts = self.load_contacts()

    def add_contact(self, name, phone, email):
        if name in self.contacts:
            choose = input("Update existing contact? (yes/no): ").strip().lower()
            if choose != "yes":
                return

        self.contacts[name] = Contact(name, phone, email)
        self.save_contacts()

    def view_contacts(self):
        if len(self.contacts) == 0:
            print("No contacts")
            return

        for contact in self.contacts.values():
            contact.display()

    def search_contact(self, search_text):
        found = False

        for contact in self.contacts.values():
            if search_text.lower() in contact.name.lower():
                contact.display()
                found = True

        if not found:
            print("No matching contacts found")

    def delete_contact(self, name):
        if name in self.contacts:
            self.contacts.pop(name)
            self.save_contacts()
            print("Deleted successfully")
        else:
            print("Contact not found")

    def edit_contact(self, name):
        if name not in self.contacts:
            print("Contact not found")
            return

        contact = self.contacts[name]

        print("\n1. Edit phone")
        print("2. Edit email")
        print("3. Edit both")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("Invalid input")
            return

        if choice == 1:
            contact.phone = input("Enter new phone: ")
        elif choice == 2:
            contact.email = input("Enter new email: ")
        elif choice == 3:
            contact.phone = input("Enter new phone: ")
            contact.email = input("Enter new email: ")
        else:
            print("Invalid option")
            return

        self.save_contacts()
        print("Contact updated")

    def save_contacts(self):
        data = {}

        for name, contact in self.contacts.items():
            data[name] = contact.to_dict()

        with open("contacts.json", "w") as file:
            json.dump(data, file)

    def load_contacts(self):
        try:
            with open("contacts.json", "r") as file:
                data = json.load(file)

            contacts = {}

            for name, info in data.items():
                contacts[name] = Contact(
                    name,
                    info["phone"],
                    info["email"]
                )

            return contacts

        except FileNotFoundError:
            return {}




def run_contact_book():
    book = ContactBook()

    while True:
        print("\n1. Add contact")
        print("2. View contacts")
        print("3. Search contact")
        print("4. Delete contact")
        print("5. Edit contact")
        print("6. Exit")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 6:
            break

        elif choice == 1:
            name = input("Enter name: ")
            phone = input("Enter number: ")
            email = input("Enter email: ")

            if "@" not in email or "." not in email.split("@")[-1]:
                print("Invalid email")
                continue

            book.add_contact(name, phone, email)

        elif choice == 2:
            book.view_contacts()

        elif choice == 3:
            search = input("Enter name: ")
            book.search_contact(search)

        elif choice == 4:
            name = input("Enter name: ")
            book.delete_contact(name)

        elif choice == 5:
            name = input("Enter name: ")
            book.edit_contact(name)

        else:
            print("Invalid option")



run_contact_book()



