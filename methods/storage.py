class Storage(float):
    def __new__(cls, value, unit):
        instance = super().__new__(cls, value)
        instance.unit = unit
        instance.value = value
        return instance

    def __str__(self):
        return f"{self.value} {self.unit}"

    def __repr__(self):
        return f"Storage({self.value}, '{self.unit}')"
        


storage_size = Storage(512, "GB")
print(repr(storage_size))
    