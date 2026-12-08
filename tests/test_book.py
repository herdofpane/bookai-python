from bookai.book import Book


class TestBook:
    def test_book_creation(self) -> None:
        book = Book("1984", "George Orwell", 1949, "978-0451524935")

        assert book.title() == "1984"
        assert book.author() == "George Orwell"
        assert book.year() == 1949
        assert book.isbn() == "978-0451524935"
        assert book.is_available()

    def test_borrow_book(self) -> None:
        book = Book("1984", "George Orwell", 1949, "978-0451524935")

        book.borrow()

        assert not book.is_available()

    def test_return_book(self) -> None:
        book = Book("1984", "George Orwell", 1949, "978-0451524935")
        book.borrow()

        book.return_book()

        assert book.is_available()
