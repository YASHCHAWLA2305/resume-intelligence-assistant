from typing import List


def chunk_text(
    text: str,
    chunk_size: int = 350,
    overlap: int = 50
) -> List[str]:
    """
    Split text into overlapping chunks for semantic search.

    Args:
        text: Full input text
        chunk_size: Number of characters per chunk
        overlap: Number of overlapping characters

    Returns:
        List of text chunks
    """

    if not text:
        return []

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
