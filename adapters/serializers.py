from typing import Any, Dict


def book_to_dict(book) -> Dict[str, Any]:
    return {
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "published_year": book.published_year,
        "created_at": book.created_at.isoformat() if hasattr(book.created_at, "isoformat") else book.created_at,
    }
