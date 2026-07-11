from ai.openai_provider import OpenAIProvider
from ai.gemini_provider import GeminiProvider

from config.ai_config import ACTIVE_PROVIDERS


class AIRouter:

    def __init__(self):

        self.providers = []

        # Load OpenAI if enabled
        if "openai" in ACTIVE_PROVIDERS:
            self.providers.append(
                OpenAIProvider()
            )

        # Load Gemini if enabled
        if "gemini" in ACTIVE_PROVIDERS:
            self.providers.append(
                GeminiProvider()
            )


    def generate_text(self, prompt: str):

        errors = []


        for provider in self.providers:

            try:

                if provider.health_check():

                    print(
                        f"Trying {provider.provider_name()}"
                    )

                    response = provider.generate_text(prompt)

                    return response


            except Exception as e:

                errors.append(
                    {
                        "provider": provider.provider_name(),
                        "error": str(e)
                    }
                )

                print(
                    f"{provider.provider_name()} failed"
                )


        return {
            "status": "error",
            "message": "All AI providers failed",
            "errors": errors
        }
