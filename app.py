from flask import Blueprint, Flask
from adapters.book_controller import register_routes
from infra.sqlalchemy_book_repository import SQLAlchemyBookRepository
from usecases.book.create_book_usecase import CreateBookUseCase
from usecases.book.delete_book_usecase import DeleteBookUseCase
from usecases.book.get_book_usecase import GetBookUseCase
from usecases.book.list_books_usecase import ListBooksUseCase
from usecases.book.update_book_usecase import UpdateBookUseCase


def create_app():
    # Injeção de Dependência
    # - Repositórios
    repository = SQLAlchemyBookRepository()

    # - Casos de Uso
    create_uc = CreateBookUseCase(repository)
    list_uc = ListBooksUseCase(repository)
    update_uc = UpdateBookUseCase(repository)
    delete_uc = DeleteBookUseCase(repository)
    get_book_uc = GetBookUseCase(repository)

    # Blueprints
    books_bp = Blueprint("books", __name__, url_prefix="/books")

    # Aplicação Flask
    app = Flask(__name__)
    app.register_blueprint(
        register_routes(
            books_bp, create_uc, list_uc, update_uc, delete_uc, get_book_uc
        ),
    )

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
