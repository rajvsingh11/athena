import pytest

from app.services.llm.llm_service import (
    LLMService,
    LLMGenerationError,
)


@pytest.mark.integration
def test_groq_llm_connection():

    service = LLMService()

    response = service.generate_response(
        messages=[
            {
                "role": "user",
                "content": (
                    "Explain PCOS in two sentences."
                ),
            }
        ]
    )

    assert isinstance(response, str)
    assert len(response) > 10

    print("\nLLM Response:")
    print(response)