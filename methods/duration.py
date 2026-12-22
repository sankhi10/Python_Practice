

class Duration(int):
    def __new__(cls, minutes, seconds):
        total = minutes * 60 + seconds
        return super().__new__(cls, total)

    def __str__(self):
        return f"{self.minutes} {self.seconds}"
    