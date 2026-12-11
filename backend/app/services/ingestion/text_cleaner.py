
import re
import unicodedata


class TextCleaner:

    @staticmethod
    def normalize_unicode(text: str) -> str:

        return unicodedata.normalize(
            "NFKC",
            text,
        )

    @staticmethod
    def normalize_line_endings(text: str) -> str:

        return text.replace("\r\n", "\n").replace(
            "\r",
            "\n",
        )

    @staticmethod
    def remove_extra_spaces(text: str) -> str:

        lines = []

        for line in text.split("\n"):

            cleaned_line = re.sub(
                r"[ \t]+",
                " ",
                line,
            )

            lines.append(cleaned_line.strip())

        return "\n".join(lines)

    @staticmethod
    def normalize_paragraphs(text: str) -> str:

        # Keep paragraph separation while removing
        # excessive blank lines.
        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text,
        )

        return text.strip()

    @classmethod
    def clean(cls, text: str) -> str:

        if not text:
            return ""

        text = cls.normalize_unicode(text)

        text = cls.normalize_line_endings(text)

        text = cls.remove_extra_spaces(text)

        text = cls.normalize_paragraphs(text)

        return text
