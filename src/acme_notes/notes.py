"""Functions for managing notes."""


def normalize_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("title must not be empty")
    return cleaned
