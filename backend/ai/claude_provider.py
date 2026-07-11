import os

from dotenv import load_dotenv
from anthropic import Anthropic

from ai.base_provider import BaseProvider


load_dotenv()


class ClaudeProvider(BaseProvider):

    def __init__(self):

        self.client = Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )


    def generate_text(self, prompt: str) -> str:

        response = self.client.messages.create(
            model="claude-3-5-sonnet-latest",
            max_tokens=1000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text


    def health_check(self) -> bool:

        return self.client.api_key is not None


    def provider_name(self) -> str:

        return "Claude"