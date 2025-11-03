from datetime import datetime
from typing import Optional
from domain.entities.book import Book
from infra.db import Base
from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column


class BookORM(Base):
    __tablename__ = "books"

    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    author: Mapped[str] = mapped_column(String(200), nullable=False)
    published_year: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    def to_entity(self) -> Book:
        return Book(
            id=self.id,
            title=self.title,
            author=self.author,
            published_year=self.published_year,
            created_at=self.created_at,
        )

    @staticmethod
    def from_entity(book: Book) -> "BookORM":
        return BookORM(
            id=book.id,
            title=book.title,
            author=book.author,
            published_year=book.published_year,
            created_at=book.created_at,
        )
