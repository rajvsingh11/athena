from app.services.embeddings.embedding_service import (
    EmbeddingService,
    EMBEDDING_DIMENSION,
)


def test_generate_embedding():

    service = EmbeddingService()

    embedding = service.generate_embedding(
        "PCOS lifestyle management includes physical activity."
    )

    assert len(embedding) == EMBEDDING_DIMENSION

    assert all(isinstance(value, float) for value in embedding)


def test_generate_embeddings():

    service = EmbeddingService()

    embeddings = service.generate_embeddings([
        "Regular physical activity supports general health.",
        "Balanced nutrition is important for healthy eating.",
    ])

    assert len(embeddings) == 2

    assert all(
        len(embedding) == EMBEDDING_DIMENSION
        for embedding in embeddings
    )