
from pathlib import Path
from typing import TypedDict

import fitz


class ExtractedPage(TypedDict):
    page_number: int
    text: str


class DocumentLoader:

    SUPPORTED_EXTENSIONS = {".pdf", ".txt"}

    @staticmethod
    def validate_file(filename: str) -> None:
        extension = Path(filename).suffix.lower()

        if extension not in DocumentLoader.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

    @staticmethod
    def load_pdf(file_path: str) -> list[ExtractedPage]:

        pages: list[ExtractedPage] = []

        try:
            with fitz.open(file_path) as document:

                if document.is_encrypted:
                    raise ValueError(
                        "Encrypted PDFs are not supported."
                    )

                if document.page_count == 0:
                    raise ValueError(
                        "PDF contains no pages."
                    )

                for index, page in enumerate(document):

                    extracted_text = page.get_text("text")

                    pages.append({
                        "page_number": index + 1,
                        "text": extracted_text,
                    })

        except fitz.FileDataError as exc:
            raise ValueError(
                "Unable to read the supplied PDF."
            ) from exc

        return pages

    @staticmethod
    def load_txt(file_path: str) -> list[ExtractedPage]:

        path = Path(file_path)

        try:
            text = path.read_text(encoding="utf-8")

        except UnicodeDecodeError as exc:
            raise ValueError(
                "Text file must use UTF-8 encoding."
            ) from exc

        except OSError as exc:
            raise ValueError(
                "Unable to read the text document."
            ) from exc

        return [{
            "page_number": 1,
            "text": text,
        }]

    @staticmethod
    def load_document(file_path: str) -> list[ExtractedPage]:

        path = Path(file_path)

        DocumentLoader.validate_file(path.name)

        extension = path.suffix.lower()

        if extension == ".pdf":
            return DocumentLoader.load_pdf(str(path))

        if extension == ".txt":
            return DocumentLoader.load_txt(str(path))

        raise ValueError("Unsupported file format.")
