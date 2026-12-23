class BookCollection:
    def __init__(self, books):
        self.books = books

    def __repr__(self):
        return f"BookCollection(books-{self.books})"

    def __len__(self):
        return len(self.books)