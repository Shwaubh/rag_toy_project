def fixed_chunk(text: str, chunk_size: int = 300, overlap: int = 75) -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("Overlap must be less than chunk size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks