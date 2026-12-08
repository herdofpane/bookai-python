from bookai.isbn_validator import ISBNValidator


class TestISBNValidator:
    def test_valid_isbn13(self) -> None:
        validator = ISBNValidator()

        assert validator.is_valid("978-0451524935")

    def test_valid_isbn10(self) -> None:
        validator = ISBNValidator()

        assert validator.is_valid("0-306-40615-2")
        assert validator.is_valid("0-8044-2957-X")

    def test_invalid_isbn(self) -> None:
        validator = ISBNValidator()

        assert not validator.is_valid("978-0451524934")
        assert not validator.is_valid("0-306-40615-3")
        assert not validator.is_valid("12345")
        assert not validator.is_valid("")
        assert not validator.is_valid("978²451524935")
