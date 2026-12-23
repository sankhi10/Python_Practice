
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


def main():
    person = Person('Alice', 30)
    print(person.name)
    print(person.age)


if __name__ == "__main__":
    main()