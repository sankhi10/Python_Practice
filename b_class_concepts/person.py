class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @property
    def email(self):
        return self.first + '.' + self.last + '@gmail.com'


geralt = Person("Geralt", "of Rivia")