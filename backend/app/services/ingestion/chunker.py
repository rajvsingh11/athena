
from dataclasses import dataclass


@dataclass
class TextChunk:

    chunk_index: int
    text: str

    page_number: int


class TextChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):

        if chunk_size <= 0:
            raise ValueError(
                "Chunk size must be greater than zero."
            )

        if chunk_overlap < 0:
            raise ValueError(
                "Chunk overlap cannot be negative."
            )

        if chunk_overlap >= chunk_size:
            raise ValueError(
                "Chunk overlap must be smaller than chunk size."
            )

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_page(
        self,
        text: str,
        page_number: int,
        starting_index: int = 0,
    ) -> list[TextChunk]:

        chunks = []

        text = text.strip()

        if not text:
            return chunks

        start = 0
        chunk_index = starting_index

        step = self.chunk_size - self.chunk_overlap

        while start < len(text):

            end = min(
                start + self.chunk_size,
                len(text),
            )

            chunk_text = text[start:end].strip()

            if chunk_text:

                chunks.append(
                    TextChunk(
                        chunk_index=chunk_index,
                        text=chunk_text,
                        page_number=page_number,
                    )
                )

                chunk_index += 1

            if end == len(text):
                break

            start += step

        return chunks

    def chunk_pages(
        self,
        pages: list[dict],
    ) -> list[TextChunk]:

        all_chunks = []

        next_index = 0

        for page in pages:

            page_chunks = self.chunk_page(
                text=page["text"],
                page_number=page["page_number"],
                starting_index=next_index,
            )

            all_chunks.extend(page_chunks)

            next_index += len(page_chunks)

        return all_chunks
