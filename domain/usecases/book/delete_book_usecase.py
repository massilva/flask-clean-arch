from domain.repositories.book_repository import BookRepository
from domain.usecases.book.dtos import DeleteBookInput, DeleteBookOutput
from domain.usecases.book.usecase import UseCase


class DeleteBookUseCase(UseCase[DeleteBookInput, DeleteBookOutput]):
    """
    Caso de uso para deletar um livro.
    """

    def __init__(self, book_repository: BookRepository) -> None:
        self.book_repository = book_repository

    def execute(self, param: DeleteBookInput) -> DeleteBookOutput:
        book = self.book_repository.find_by_id(param.id)
        if not book:
            return DeleteBookOutput(success=True)

        self.book_repository.delete(param.id)
        return DeleteBookOutput(success=True)
