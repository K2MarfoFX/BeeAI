import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


class OpenAIProvider:

    def __init__(self):

        api_key = os.getenv(
            "OPENAI_API_KEY"
        )

        if not api_key:

            raise Exception(
                "OPENAI_API_KEY missing from .env"
            )


        self.client = OpenAI(
            api_key=api_key
        )


    def provider_name(self):

        return "OpenAI"


    def health_check(self):

        return True


    def generate_text(self, prompt, model=None):

        if model is None:

            model = "gpt-4.1-mini"


        response = self.client.chat.completions.create(

            model=model,

            messages=[

                {
                    "role": "system",
                    "content": (
                        "You are BeeAI, an advanced AI assistant."
                    )
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.7

        )


        return response.choices[0].message.content