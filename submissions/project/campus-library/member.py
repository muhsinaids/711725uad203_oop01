class Member:
    def __init__(self, name, max_books=3):
        self.name = name
        self.max_books = max_books
        self._books = []

    @property
    def max_books(self):
        return self._max_books

    @max_books.setter
    def max_books(self, value):
        if not 1 <= value <= 10:
            raise ValueError("max_books must be between 1 and 10")
        self._max_books = value

    @property
    def books(self):
        return tuple(self._books)

    def can_borrow(self):
        return len(self._books) < self.max_books

    def borrow_book(self, book):
        if self.can_borrow() and book.borrow():
            self._books.append(book)
            return True
        return False