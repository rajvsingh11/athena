from sqlalchemy.orm import Session

from app.services.retrieval.retrieval_service import (
    RetrievalService,
)

from app.services.llm.llm_service import (
    LLMService,
    LLMGenerationError,
)

from app.services.rag.context_builder import (
    ContextBuilder,
)

from app.services.rag.prompt_template import (
    build_rag_messages,
)


class RAGService:

    def __init__(self):

        self.retrieval_service = RetrievalService()

        self.llm_service = LLMService()

        self.context_builder = ContextBuilder()

    def generate_answer(
        self,
        db: Session,
        query: str,
        top_k: int = 5,
    ) -> dict:

        if not query or not query.strip():

            raise ValueError(
                "Query cannot be empty."
            )

        # STEP 1: Retrieve relevant medical evidence

        retrieved_chunks = (
            self.retrieval_service.retrieve(
                db=db,
                query=query,
                top_k=top_k,
            )
        )

        # STEP 2: Handle insufficient evidence

        if not retrieved_chunks:

            return {
                "answer": (
                    "I could not find sufficient "
                    "supporting medical evidence "
                    "in Athena's current knowledge "
                    "base to answer this question. "
                    "Please consult a qualified "
                    "healthcare professional for "
                    "medical guidance."
                ),
                "sources": [],
                "total_sources": 0,
                "insufficient_evidence": True,
            }

        # STEP 3: Build context

        context = (
            self.context_builder.build_context(
                retrieved_chunks
            )
        )

        # STEP 4: Construct prompt

        messages = build_rag_messages(
            query=query,
            context=context,
        )

        # STEP 5: Generate response

        try:

            answer = (
                self.llm_service.generate_response(
                    messages=messages
                )
            )

        except LLMGenerationError:
            raise

        # STEP 6: Prepare source metadata

        sources = []

        for index, chunk in enumerate(
            retrieved_chunks,
            start=1,
        ):

            sources.append({
                "chunk_id": chunk["chunk_id"],
                "document_id": chunk["document_id"],
                "document_title": (
                    chunk["document_title"]
                ),
                "source": chunk.get("source"),
                "page_number": chunk["page_number"],
                "similarity_score": (
                    chunk["similarity_score"]
                ),
            })

        return {
            "answer": answer,
            "sources": sources,
            "total_sources": len(sources),
            "insufficient_evidence": False,
        }