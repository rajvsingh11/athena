from app.services.rag.context_builder import (
    ContextBuilder,
)


def test_context_builder():

    chunks = [
        {
            "document_title": "PCOS Guideline",
            "source": "International PCOS Network",
            "page_number": 14,
            "content": "Lifestyle modification is important.",
        },
        {
            "document_title": "Nutrition Review",
            "source": "Journal Article",
            "page_number": 5,
            "content": "Balanced nutrition is discussed.",
        },
    ]

    context = ContextBuilder.build_context(chunks)

    assert "[Source 1]" in context
    assert "[Source 2]" in context

    assert "PCOS Guideline" in context
    assert "Nutrition Review" in context