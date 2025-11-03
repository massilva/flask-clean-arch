from flask import Flask
from adapters.http_controller import register_routes, bp as books_bp
from infra.sqlalchemy_book_repository import SQLAlchemyBookRepository


def create_app():
    repository = SQLAlchemyBookRepository()

    app = Flask(__name__)
    app.register_blueprint(register_routes(books_bp, repository))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
