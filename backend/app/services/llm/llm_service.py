from groq import Groq, APIError

from app.core.config import settings


class LLMGenerationError(Exception):
    """Raised when LLM generation fails."""
    pass


class LLMService:

    def __init__(self):

        if settings.LLM_PROVIDER != "groq":
            raise ValueError(
                f"Unsupported LLM provider: "
                f"{settings.LLM_PROVIDER}"
            )

        if not settings.GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is not configured."
            )

        self.model = settings.LLM_MODEL

        self.client = Groq(
            api_key=settings.GROQ_API_KEY,
            timeout=settings.LLM_TIMEOUT_SECONDS,
            max_retries=2,
        )

    def generate_response(
        self,
        messages: list[dict[str, str]],
    ) -> str:

        if not messages:
            raise ValueError(
                "Messages cannot be empty."
            )

        try:

            completion = (
                self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=settings.LLM_TEMPERATURE,
                    max_completion_tokens=(
                        settings.LLM_MAX_COMPLETION_TOKENS
                    ),
                    reasoning_effort=(
                        settings.LLM_REASONING_EFFORT
                    ),
                    reasoning_format="hidden",
                )
            )

            response = (
                completion.choices[0]
                .message.content
            )

            if not response or not response.strip():
                raise LLMGenerationError(
                    "The LLM returned an empty response."
                )

            return response.strip()

        except APIError as exc:

            raise LLMGenerationError(
                "Groq API request failed."
            ) from exc

        except LLMGenerationError:
            raise

        except Exception as exc:

            raise LLMGenerationError(
                "Unexpected LLM generation failure."
            ) from exc