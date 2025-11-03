from domain.repositories.book_repository import BookRepository
from domain.usecases.book.dtos import UpdateBookInput, UpdateBookOutput
from domain.usecases.book.usecase import UseCase


class UpdateBookUseCase(UseCase[UpdateBookInput, UpdateBookOutput]):
    """
    Caso de uso para atualizar um livro existente.
    """

    def __init__(self, book_repository: BookRepository) -> None:
        self.book_repository = book_repository

    def execute(self, param: UpdateBookInput) -> UpdateBookOutput:
        book = self.book_repository.find_by_id(param.id)
        if not book:
            raise ValueError("Livro não encontrado")

        if param.title is not None:
            book.title = param.title
        if param.price is not None:
            book.price = param.price

        updated = self.book_repository.update(book)
        return UpdateBookOutput(
            id=updated.id,
            title=updated.title,
            price=updated.price
        )
