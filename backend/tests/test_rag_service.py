from unittest.mock import MagicMock

from app.services.rag.rag_service import RAGService


def test_rag_returns_insufficient_evidence():

    service = RAGService()

    service.retrieval_service = MagicMock()

    service.llm_service = MagicMock()

    service.retrieval_service.retrieve.return_value = []

    result = service.generate_answer(
        db=MagicMock(),
        query="What is PCOS?",
        top_k=5,
    )

    assert result["insufficient_evidence"] is True

    assert result["sources"] == []

    service.llm_service.generate_response.assert_not_called()

def test_rag_generates_grounded_response():

    service = RAGService()

    service.retrieval_service = MagicMock()

    service.context_builder = MagicMock()

    service.llm_service = MagicMock()

    service.retrieval_service.retrieve.return_value = [
        {
            "chunk_id": 1,
            "document_id": 10,
            "document_title": "PCOS Guideline",
            "source": "International PCOS Network",
            "page_number": 14,
            "chunk_index": 0,
            "content": (
                "Lifestyle intervention is recommended."
            ),
            "similarity_score": 0.9,
        }
    ]

    service.context_builder.build_context.return_value = (
        "[Source 1] Lifestyle intervention is recommended."
    )

    service.llm_service.generate_response.return_value = (
        "Lifestyle intervention is important. [Source 1]"
    )

    result = service.generate_answer(
        db=MagicMock(),
        query="What lifestyle approaches are recommended?",
        top_k=5,
    )

    assert result["insufficient_evidence"] is False

    assert "[Source 1]" in result["answer"]

    assert result["total_sources"] == 1

    assert result["sources"][0]["document_id"] == 10

    service.llm_service.generate_response.assert_called_once()