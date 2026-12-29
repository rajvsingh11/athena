class ContextBuilder:

    @staticmethod
    def build_context(
        retrieved_chunks: list[dict],
    ) -> str:

        if not retrieved_chunks:
            return ""

        context_parts = []

        for index, chunk in enumerate(
            retrieved_chunks,
            start=1,
        ):

            source_text = f"""
[Source {index}]

Document: {chunk['document_title']}

Source: {chunk.get('source') or 'Not available'}

Page: {chunk['page_number']}

Content:
{chunk['content']}
"""

            context_parts.append(
                source_text.strip()
            )

        return "\n\n".join(context_parts)