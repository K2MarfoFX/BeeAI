import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


class GeminiProvider:

    def __init__(self):

        api_key = os.getenv(
            "GEMINI_API_KEY"
        )

        if not api_key:

            raise Exception(
                "GEMINI_API_KEY missing from .env"
            )


        self.client = genai.Client(
            api_key=api_key
        )


    def provider_name(self):

        return "Gemini"


    def health_check(self):

        return True


    def generate_text(self, prompt, model=None):

        if model is None:

            model = "gemini-2.0-flash"


        response = self.client.models.generate_content(

            model=model,

            contents=prompt

        )


        return response.text
