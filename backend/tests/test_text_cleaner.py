from app.services.ingestion.text_cleaner import TextCleaner


def test_clean_whitespace():

    raw_text = "PCOS    management\n\n\n Lifestyle   changes"

    result = TextCleaner.clean(raw_text)

    assert result == "PCOS management\n\nLifestyle changes"


def test_clean_empty_text():

    assert TextCleaner.clean("") == ""


def test_preserve_paragraphs():

    raw_text = "Paragraph one.\n\nParagraph two."

    result = TextCleaner.clean(raw_text)

    assert result == raw_text