
import pytest

from app.services.ingestion.chunker import TextChunker


def test_chunker_creates_multiple_chunks():

    text = "A" * 2500

    chunker = TextChunker(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = chunker.chunk_page(
        text=text,
        page_number=1,
    )

    assert len(chunks) == 3

    assert len(chunks[0].text) == 1000
    assert len(chunks[1].text) == 1000
    assert len(chunks[2].text) == 900


def test_chunk_overlap():

    text = "A" * 2000

    chunker = TextChunker(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = chunker.chunk_page(
        text=text,
        page_number=1,
    )

    assert chunks[0].text[-200:] == chunks[1].text[:200]


def test_empty_text():

    chunker = TextChunker()

    chunks = chunker.chunk_page(
        text="",
        page_number=1,
    )

    assert chunks == []


def test_invalid_overlap():

    with pytest.raises(ValueError):

        TextChunker(
            chunk_size=500,
            chunk_overlap=500,
        )


def test_chunk_indices_continue_across_pages():

    chunker = TextChunker(
        chunk_size=100,
        chunk_overlap=20,
    )

    pages = [
        {"page_number": 1, "text": "A" * 250},
        {"page_number": 2, "text": "B" * 150},
    ]

    chunks = chunker.chunk_pages(pages)

    assert [c.chunk_index for c in chunks] == list(
        range(len(chunks))
    )

    assert all(c.page_number == 1 for c in chunks[:3])
    assert all(c.page_number == 2 for c in chunks[3:])
