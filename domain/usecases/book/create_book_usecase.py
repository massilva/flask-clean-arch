from domain.entities.book import Book
from domain.repositories.book_repository import BookRepository
from domain.usecases.book.dtos import CreateBookInput, CreateBookOutput
from domain.usecases.book.usecase import UseCase


class CreateBookUseCase(UseCase[CreateBookInput, CreateBookOutput]):
    """
    Caso de uso para criar um livro.
    """

    def __init__(self, book_repository: BookRepository) -> None:
        self.book_repository = book_repository

    def execute(self, param: CreateBookInput) -> CreateBookOutput:
        book = Book.create(param.title, param.price)
        saved = self.book_repository.save(book)
        return CreateBookOutput(
            id=saved.id,
            title=saved.title,
            price=saved.price
        )
