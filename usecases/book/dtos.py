from dataclasses import dataclass
from typing import List, Optional


@dataclass
class CreateBookInput:
    title: str
    price: float


@dataclass
class CreateBookOutput:
    id: str
    title: str
    price: float


@dataclass
class UpdateBookInput:
    id: str
    title: Optional[str] = None
    price: Optional[float] = None


@dataclass
class UpdateBookOutput:
    id: str
    title: str
    price: float


@dataclass
class BookItemOutput:
    id: str
    title: str
    price: float


@dataclass
class ListBooksOutput:
    books: List[BookItemOutput]


@dataclass
class DeleteBookInput:
    id: str


@dataclass
class DeleteBookOutput:
    success: bool


@dataclass
class GetBookInput:
    id: str


@dataclass
class GetBookOutput:
    id: str
    title: str
    price: float
