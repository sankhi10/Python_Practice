
class Employee_Public:
    def __init__(self, first, last, birth_date):
        self.first = first
        self.last = last
        #self.email = first + "." + last + "@email.com"
        self.birth_date = birth_date

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def email(self):
        return '{}.{}@email.com'.format(self.first, self.last)


class Employee_Public_Decorator:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def email(self):
        return '{}.{}@email.com'.format(self.first, self.last)

    @property
    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    @fullname.setter
    def fullname(self, name):
        first, last = name.split(' ')
        self.first = first
        self.last = last

    @fullname.deleter
    def fullname(self):
        print('Delete name!')
        self.first = None
        self.last = None

   


def main():
    #for_public_employee()
    for_public_employee_decorator()


def for_public_employee():
    sand = Employee_Public('sand','khi',9-12-1979)
    sand.first = "Rock"
    print(sand.first)
    print(sand.last)
    #print(sand.email)
    print(sand.email())
    print(sand.fullname())


def for_public_employee_decorator():
    sand = Employee_Public_Decorator('john','smith')
    sand.fullname = "Bill Garner"
    print(sand.first)
    #sand.first = "Rock"
    print(sand.email)
    print(sand.fullname)
    #sand.fullname = "john doe" ###gives error if we will not have setter

    del sand.fullname


if __name__ == "__main__":
    main()