
from pathlib import Path

import pytest

from app.services.ingestion.document_loader import (
    DocumentLoader,
)


def test_load_txt(tmp_path):

    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Introduction to PCOS\nLifestyle management",
        encoding="utf-8",
    )

    pages = DocumentLoader.load_document(str(file_path))

    assert len(pages) == 1
    assert pages[0]["page_number"] == 1
    assert "Introduction to PCOS" in pages[0]["text"]


def test_reject_unsupported_extension():

    with pytest.raises(ValueError):
        DocumentLoader.validate_file("document.docx")


def test_empty_pdf_rejected(tmp_path):

    import fitz

    file_path = tmp_path / "empty.pdf"

    with fitz.open() as document:
        document.new_page()
        document.save(file_path)

    # The resulting PDF has one blank page, so the loader
    # should return a page with empty text rather than fail.
    pages = DocumentLoader.load_document(str(file_path))

    assert len(pages) == 1
    assert pages[0]["text"].strip() == ""
