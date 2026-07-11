from ai.openai_provider import OpenAIProvider
from ai.gemini_provider import GeminiProvider


class AIRouter:


	def __init__(self):

		self.providers = [

			OpenAIProvider(),

			GeminiProvider()

		]


	def generate_text(self, prompt: str):


		errors = []


		for provider in self.providers:

			try:

				if provider.health_check():

					print(
						f"Trying {provider.provider_name()}"
					)


					return provider.generate_text(prompt)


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


		raise Exception(
			{
				"message": "All AI providers failed",
				"errors": errors
			}
		)

