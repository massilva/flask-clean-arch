from domain.repositories.book_repository import BookRepository
from domain.usecases.book.dtos import BookItemOutput, ListBooksOutput
from domain.usecases.book.usecase import UseCase


class ListBooksUseCase(UseCase[None, ListBooksOutput]):
    """
    Caso de uso para listar todos os livros.
    """

    def __init__(self, book_repository: BookRepository) -> None:
        self.book_repository = book_repository

    def execute(self, param: None = None) -> ListBooksOutput:
        books = self.book_repository.list_all()
        items = [BookItemOutput(id=b.id, title=b.title, price=b.price) for b in books]
        return ListBooksOutput(books=items)
