#Inheritence

class Parent:
    def __init__(self):
        self.speaks = ['English']


class Child(Parent):
    def __init__(self):
        super().__init__()
        self.speaks.append('German')
