
class Label_Public:
    def __init__(self, text, font):
         self.text = text
         self.font = font

    def __str__(self):
        return (f"{self.__dict__['text']} is "
                f"{self.__dict__['font']} ")

    def __repr__(self):
        return (f"{self.__class__.__name__}  " 
                f"(text={self.text!r}, font={self.font!r})")

class Label_NonPublic:
    def __init__(self, text, font):
        self._text = text
        self._font = font

    def get_text(self):
        return self._text

    def set_text(self, value):
        self._text = value

    def get_font(self):
            return self._font
    
    def set_font(self, value):
        self._font = value

    


    