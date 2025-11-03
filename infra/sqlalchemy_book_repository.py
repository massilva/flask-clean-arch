from typing import Optional, List
from infra.db import Base, SessionLocal
from domain.entities import Book
from domain.repositories import BookRepository
from infra.models.book_orm import BookORM


class SQLAlchemyBookRepository(BookRepository):
    """
    Implementação do repositório de livros usando SQLAlchemy.
    """

    def __init__(self):
        Base.metadata.create_all(bind=SessionLocal().bind)

    def add(self, book: Book) -> None:
        with SessionLocal() as session:
            orm = BookORM.from_entity(book)
            session.add(orm)
            session.commit()

    def get(self, book_id: str) -> Optional[Book]:
        with SessionLocal() as session:
            orm = session.get(BookORM, book_id)
            return orm.to_entity() if orm else None

    def list(self) -> List[Book]:
        with SessionLocal() as session:
            rows = session.query(BookORM).all()
            return [r.to_entity() for r in rows]

    def update(self, book: Book) -> None:
        with SessionLocal() as session:
            orm = session.get(BookORM, book.id)
            if not orm:
                raise KeyError("not found")
            orm.title = book.title
            orm.author = book.author
            orm.published_year = book.published_year
            session.add(orm)
            session.commit()

    def delete(self, book_id: str) -> None:
        with SessionLocal() as session:
            orm = session.get(BookORM, book_id)
            if orm:
                session.delete(orm)
                session.commit()
