from ai.openai_provider import OpenAIProvider
from ai.gemini_provider import GeminiProvider

from config.ai_config import ACTIVE_PROVIDERS
from config.models import MODELS


class AIRouter:

    def __init__(self):

        self.providers = []

        # Load active providers from config

        if "openai" in ACTIVE_PROVIDERS:
            self.providers.append(
                OpenAIProvider()
            )

        if "gemini" in ACTIVE_PROVIDERS:
            self.providers.append(
                GeminiProvider()
            )


    def generate_text(self, prompt: str, task_type="fast"):

        errors = []

        # Select model profile

        selected_models = MODELS.get(
            task_type,
            MODELS["fast"]
        )


        print(
            f"Task type: {task_type}"
        )

        print(
            f"Available models: {selected_models}"
        )


        for provider in self.providers:

            try:

                provider_name = provider.provider_name()


                print(
                    f"Trying {provider_name}"
                )


                if provider_name.lower() == "openai":

                    model = selected_models.get(
                        "openai"
                    )


                elif provider_name.lower() == "gemini":

                    model = selected_models.get(
                        "gemini"
                    )


                else:

                    model = None


                response = provider.generate_text(
                    prompt,
                    model=model
                )


                return response


            except Exception as e:

                errors.append(
                    {
                        "provider": provider_name,
                        "error": str(e)
                    }
                )


                print(
                    f"{provider_name} failed"
                )


        return {

            "status": "error",

            "message": "All AI providers failed",

            "errors": errors

        }
