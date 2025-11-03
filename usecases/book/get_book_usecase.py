from domain.repositories.book_repository import BookRepository
from usecases.book.dtos import GetBookInput, GetBookOutput
from usecases.book.usecase import UseCase


class GetBookUseCase(UseCase[GetBookInput, GetBookOutput]):
    """
    Caso de uso para obter um livro pelo ID.
    """

    def __init__(self, book_repository: BookRepository) -> None:
        self.book_repository = book_repository

    def execute(self, param: GetBookInput) -> GetBookOutput:
        book = self.book_repository.find_by_id(param.id)
        if not book:
            raise ValueError(f"Livro com id '{param.id}' não encontrado")

        return GetBookOutput(
            id=book.id,
            title=book.title,
            price=book.price
        )
