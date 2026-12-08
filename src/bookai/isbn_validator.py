import re
from collections.abc import Sequence
from typing import Final, Protocol

ISBN_10_LENGTH: Final[int] = 10
ISBN_10_MODULO: Final[int] = 11
ISBN_10_CHECK_X: Final[str] = "X"
ISBN_10_CHECK_X_VALUE: Final[int] = 10
ISBN_10_PATTERN: Final[re.Pattern[str]] = re.compile(r"^\d{9}[\dX]$", re.ASCII)

ISBN_13_LENGTH: Final[int] = 13
ISBN_13_MODULO: Final[int] = 10
ISBN_13_WEIGHTS: Final[tuple[int, int]] = (1, 3)
ISBN_13_PATTERN: Final[re.Pattern[str]] = re.compile(r"^(?:978|979)\d{10}$", re.ASCII)


class ISBNFormatValidator(Protocol):
    """Contract for a format-specific ISBN validation strategy."""

    def supports(self, normalized_isbn: str) -> bool: ...

    def is_valid(self, normalized_isbn: str) -> bool: ...


class ISBN10Validator:
    """Validate normalized ISBN-10 identifiers."""

    def supports(self, normalized_isbn: str) -> bool:
        return len(normalized_isbn) == ISBN_10_LENGTH

    def is_valid(self, normalized_isbn: str) -> bool:
        if not ISBN_10_PATTERN.fullmatch(normalized_isbn):
            return False

        total = sum(
            (ISBN_10_LENGTH - index) * self._digit_value(char)
            for index, char in enumerate(normalized_isbn)
        )
        return total % ISBN_10_MODULO == 0

    @staticmethod
    def _digit_value(char: str) -> int:
        return ISBN_10_CHECK_X_VALUE if char == ISBN_10_CHECK_X else int(char)


class ISBN13Validator:
    """Validate normalized ISBN-13 identifiers."""

    def supports(self, normalized_isbn: str) -> bool:
        return len(normalized_isbn) == ISBN_13_LENGTH

    def is_valid(self, normalized_isbn: str) -> bool:
        if not ISBN_13_PATTERN.fullmatch(normalized_isbn):
            return False

        total = sum(
            int(digit) * ISBN_13_WEIGHTS[index % len(ISBN_13_WEIGHTS)]
            for index, digit in enumerate(normalized_isbn)
        )
        return total % ISBN_13_MODULO == 0


class ISBNValidator:
    """Validate ISBN identifiers by delegating to format strategies."""

    def __init__(self, validators: Sequence[ISBNFormatValidator] | None = None) -> None:
        self._validators: tuple[ISBNFormatValidator, ...] = (
            tuple(validators) if validators is not None else (ISBN10Validator(), ISBN13Validator())
        )

    def is_valid(self, isbn: str) -> bool:
        normalized = self._normalize(isbn)
        for validator in self._validators:
            if validator.supports(normalized):
                return validator.is_valid(normalized)
        return False

    @staticmethod
    def _normalize(isbn: str) -> str:
        return isbn.replace("-", "").replace(" ", "").upper()


class ISBNValidator:
    """Validate ISBN identifiers by delegating to format strategies."""

    def __init__(self, validators: Sequence[ISBNFormatValidator] | None = None) -> None:
        self._validators: tuple[ISBNFormatValidator, ...] = (
            tuple(validators)
            if validators is not None
            else (ISBN10Validator(), ISBN13Validator())
        )

    def is_valid(self, isbn: str) -> bool:
        normalized = self._normalize(isbn)
        for validator in self._validators:
            if validator.supports(normalized):
                return validator.is_valid(normalized)
        return False

    @staticmethod
    def _normalize(isbn: str) -> str:
        return isbn.replace("-", "").replace(" ", "").upper()
