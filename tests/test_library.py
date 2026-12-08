from bookai.book import Book
from bookai.library import Library
from bookai.library_member import LibraryMember


class TestLibrary:
    def test_library_starts_empty(self) -> None:
        library = Library()

        assert library.books() == []
        assert library.members() == []

    def test_add_book(self) -> None:
        library = Library()
        book = Book("1984", "George Orwell", 1949, "978-0451524935")

        library.add_book(book)

        assert library.books() == [book]

    def test_add_member(self) -> None:
        library = Library()
        member = LibraryMember("1", "Alice", "alice@example.com")

        library.add_member(member)

        assert library.members() == [member]
