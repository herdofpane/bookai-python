import pytest

from bookai.book import Book
from bookai.library_member import LibraryMember


class TestLibraryMember:
    def test_member_creation(self) -> None:
        member = LibraryMember("1", "Alice", "alice@example.com")

        assert member.member_id() == "1"
        assert member.name() == "Alice"
        assert member.email() == "alice@example.com"
        assert member.borrowed_books() == []

    def test_borrow_book(self) -> None:
        member = LibraryMember("1", "Alice", "alice@example.com")
        book = Book("1984", "George Orwell", 1949, "978-0451524935")

        member.borrow_book(book)

        assert member.borrowed_books() == [book]
        assert not book.is_available()

    def test_return_book(self) -> None:
        member = LibraryMember("1", "Alice", "alice@example.com")
        book = Book("1984", "George Orwell", 1949, "978-0451524935")
        member.borrow_book(book)

        member.return_book(book)

        assert member.borrowed_books() == []
        assert book.is_available()

    def test_return_unborrowed_book_raises_error(self) -> None:
        member = LibraryMember("1", "Alice", "alice@example.com")
        book = Book("1984", "George Orwell", 1949, "978-0451524935")

        with pytest.raises(ValueError, match=r"not in list"):
            member.return_book(book)
