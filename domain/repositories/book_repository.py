from typing import Protocol, List, Optional
from domain.entities import Book


class BookRepository(Protocol):
    """
    Interface para o repositório de livros.
    """
    def add(self, book: Book) -> None:
        ...

    def get(self, book_id: str) -> Optional[Book]:
        ...

    def list(self) -> List[Book]:
        ...

    def update(self, book: Book) -> None:
        ...

    def delete(self, book_id: str) -> None:
        ...
