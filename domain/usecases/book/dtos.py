from dataclasses import dataclass
from typing import Optional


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
