import os
#Write only Properties Attribute
class Users:
    def __init__(self, name, password):
        self.name = name
        self.password = password

    @property
    def password(self):
        raise AttributeError("Password is write only")

    @password.setter
    def name(self, plaintext):
        salt = os.urandon(32)
        self._hashed_password = hashlib.pbkdf2_hmac(
            "sha256", plaintext.encode("uft-8"), salt, 100_00
        )