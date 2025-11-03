from flask import Blueprint, request, jsonify
from adapters.serializers import book_to_dict
from usecases.book.dtos import (
    CreateBookInput, CreateBookOutput, DeleteBookInput, DeleteBookOutput, GetBookInput,
    GetBookOutput, ListBooksOutput, UpdateBookInput, UpdateBookOutput
)
from usecases.book.usecase import UseCase
from usecases.errors import NotFoundError, ValidationError


def register_routes(
    bp: Blueprint,
    create_uc: UseCase[CreateBookInput, CreateBookOutput],
    list_uc: UseCase[None, ListBooksOutput],
    update_uc: UseCase[UpdateBookInput, UpdateBookOutput],
    delete_uc: UseCase[DeleteBookInput, DeleteBookOutput],
    get_book_uc: UseCase[GetBookInput, GetBookOutput],
) -> Blueprint:
    """
    Registra as rotas relacionadas a livros no Blueprint fornecido, aplicando injeção de dependência
    para os casos de uso (use cases) responsáveis por cada operação.

    Args:
        bp (Blueprint): Instância do Blueprint Flask onde as rotas serão registradas.
        create_uc (UseCase[CreateBookInput, Book]): Caso de uso responsável por criar um livro.
        list_uc (UseCase[None, list[Book]]): Caso de uso responsável por listar todos os livros.
        update_uc (UseCase[UpdateBookInput, Book]): Caso de uso responsável por atualizar um livro existente.
        delete_uc (UseCase[str, None]): Caso de uso responsável por excluir um livro com base em seu ID.
        get_book_uc (UseCase[GetBookInput, GetBookOutput]): Caso de uso responsável por obter detalhes de
            um livro específico.

    Returns:
        Blueprint: O Blueprint Flask com todas as rotas de livros registradas.
    """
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

    @bp.route("/<book_id>", methods=["GET"])
    def get_book(book_id: str):
        input_data = GetBookInput(id=book_id)
        output = get_book_uc.execute(input_data)
        return jsonify(output.__dict__), 200

    return bp
