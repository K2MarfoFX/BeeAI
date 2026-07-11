import os

from dotenv import load_dotenv
from google import genai

from ai.base_provider import BaseProvider


load_dotenv()


class GeminiProvider(BaseProvider):

    def __init__(self):

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )


    def generate_text(self, prompt: str) -> str:

        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text


    def health_check(self) -> bool:

        return os.getenv("GEMINI_API_KEY") is not None


    def provider_name(self) -> str:

        return "Gemini"
