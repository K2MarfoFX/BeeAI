import os

from dotenv import load_dotenv
from openai import OpenAI

from ai.base_provider import BaseProvider


load_dotenv()


class OpenAIProvider(BaseProvider):

	def __init__(self):

		self.client = OpenAI(
			api_key=os.getenv("OPENAI_API_KEY")
		)


	def generate_text(self, prompt: str) -> str:

		response = self.client.chat.completions.create(
			model="gpt-4.1-mini",
			messages=[
				{
					"role": "user",
					"content": prompt
				}
			]
		)

		return response.choices[0].message.content


	def health_check(self) -> bool:

		try:

			return self.client.api_key is not None

		except Exception:

			return False


	def provider_name(self) -> str:

		return "OpenAI"


