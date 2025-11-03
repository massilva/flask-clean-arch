from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import uuid


@dataclass(frozen=True)
class Book:
    """
    Representação de um livro.

    **obs**: A classe é imutável.
    """
    id: str
    title: str
    author: str
    published_year: Optional[int]
    created_at: datetime

    @staticmethod
    def create(title: str, author: str, published_year: Optional[int] = None) -> "Book":
        """
        Cria a instância de Book, validando os parâmetros de entrada.

        :param title: O título do livro.
        :param author: O autor do livro.
        :param published_year: O ano de publicação do livro.
        :return: A instância de Book criada.
        """
        if not title or not title.strip():
            raise ValueError("title is required")
        if not author or not author.strip():
            raise ValueError("author is required")

        return Book(
            id=str(uuid.uuid4()),
            title=title.strip(),
            author=author.strip(),
            published_year=published_year,
            created_at=datetime.now(),
        )
