"""Задача 3"""
class PhoneBook:
    def __init__(self):
        self.contacts: dict[str, str] = {}

    def add_contact(self, name: str, phone: str) -> None:
        if not isinstance(name, str) or not isinstance(phone, str):
            raise TypeError("name и phone должны быть строками")
        self.contacts[name] = phone

    def get_phone(self, name: str) -> Optional[str]:
        return self.contacts.get(name)

    def list_contacts(self) -> List[str]:
        return list(self.contacts.keys())

pb = PhoneBook()
pb.add_contact(name="Анна", phone="+79123456789")
pb.add_contact(name="Борис", phone="+79234567890")

print(pb.get_phone("Анна"))
print(pb.list_contacts())
print(pb.get_phone("Вася"))


