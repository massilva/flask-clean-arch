from flask import Blueprint, request, jsonify
from adapters.serializers import book_to_dict
from usecases.book.create_book_usecase import CreateBookUseCase
from usecases.book.delete_book_usecase import DeleteBookUseCase
from usecases.book.dtos import CreateBookInput, UpdateBookInput
from usecases.book.list_books_usecase import ListBooksUseCase
from usecases.book.update_book_usecase import UpdateBookUseCase
from usecases.errors import NotFoundError, ValidationError

bp = Blueprint("books", __name__, url_prefix="/books")


def register_routes(bp, repository):
    create_uc = CreateBookUseCase(repository)
    list_uc = ListBooksUseCase(repository)
    update_uc = UpdateBookUseCase(repository)
    delete_uc = DeleteBookUseCase(repository)

    @bp.route("", methods=["POST"])
    def create_book():
        payload = request.get_json() or {}
        dto = CreateBookInput(
            title=payload.get("title", ""),
            author=payload.get("author", ""),
            published_year=payload.get("published_year"),
        )
        try:
            book = create_uc.execute(dto)
            return jsonify(book_to_dict(book)), 201
        except ValidationError as e:
            return jsonify({"error": str(e)}), 400
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("", methods=["GET"])
    def list_books():
        books = list_uc.execute()
        return jsonify([book_to_dict(b) for b in books]), 200

    @bp.route("/<book_id>", methods=["PUT"])
    def update_book(book_id: str):
        payload = request.get_json() or {}
        dto = UpdateBookInput(
            id=book_id,
            title=payload.get("title"),
            author=payload.get("author"),
            published_year=payload.get("published_year"),
        )
        try:
            updated = update_uc.execute(dto)
            return jsonify(book_to_dict(updated)), 200
        except NotFoundError:
            return jsonify({"error": "not found"}), 404
        except ValidationError as e:
            return jsonify({"error": str(e)}), 400

    @bp.route("/<book_id>", methods=["DELETE"])
    def delete_book(book_id: str):
        try:
            delete_uc.execute(book_id)
            return "", 204
        except NotFoundError:
            return jsonify({"error": "not found"}), 404

    return bp
