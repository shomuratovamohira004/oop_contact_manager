class Contact:
    def init(self, name, phone, email=None):
        self.name = name
        self.phone = phone
        self.email = email

    def str(self):
        return f"Name: {self.name} | Phone: {self.phone} | Email: {self.email}"


class ContactManager:
    def init(self):
        self.contacts = []

    def add_contact(self, name, phone, email=None):
        contact = Contact(name, phone, email)
        self.contacts.append(contact)
        print("\nKontakt qo'shildi!")

    def view_contacts(self):
        if not self.contacts:
            print("\nKontaktlar ro'yxati bo'sh.")
            return

        print("\n Kontaktlar ro'yxati:")
        for index, contact in enumerate(self.contacts, start=1):
            print(f"{index}. {contact}")

    def update_contact(self, index, name=None, phone=None, email=None):
        if index < 0 or index >= len(self.contacts):
            print("\n Index xato!")
            return

        contact = self.contacts[index]

        if name:
            contact.name = name
        if phone:
            contact.phone = phone
        if email:
            contact.email = email

        print("\n Kontakt yangilandi!")

    def delete_contact(self, index):
        if index < 0 or index >= len(self.contacts):
            print("\n Index xato.")
            return

        removed = self.contacts.pop(index)
        print(f"\n O'chirilgan kontakt: {removed.name}")


def menu():
    print("""
======== CONTACT MANAGER ========
1. Add Contact
2. View Contacts
3. Update Contact
4. Delete Contact
5. Exit
=================================
""")


def main():
    manager = ContactManager()

    while True:
        menu()
        choice = input("Tanlang: ")

        if choice == "1":
            name = input("Ism kiriting: ")
            phone = input("Telefon kiriting: ")
            email = input("Email kiriting : ") or None
            manager.add_contact(name, phone, email)

        elif choice == "2":
            manager.view_contacts()

        elif choice == "3":
            manager.view_contacts()
            try:
                index = int(input("\nYangilash uchun raqam kiriting: ")) - 1
                name = input("Yangi ism : ")
                phone = input("Yangi telefon: ")
                email = input("Yangi email: ")
                manager.update_contact(index, name or None, phone or None, email or None)
            except ValueError:
                print("\n Faqat raqam kiriting!")

        elif choice == "4":
            manager.view_contacts()
            try:
                index = int(input("\nO'chirish uchun raqam tanlang: ")) - 1
                manager.delete_contact(index)
            except ValueError:
                print("\n Faqat raqam kiriting!")

        elif choice == "5":
            print("\n Dastur tugadi!")
            break

        else:
            print("\n Noto'g'ri tanlov!")


if __name__ == "main":
    main()
