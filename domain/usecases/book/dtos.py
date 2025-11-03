from dataclasses import dataclass


@dataclass
class CreateBookInput:
    title: str
    price: float


@dataclass
class CreateBookOutput:
    id: str
    title: str
    price: float
