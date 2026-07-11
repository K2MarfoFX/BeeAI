
from abc import ABC, abstractmethod


class BaseProvider(ABC):

	@abstractmethod
	def generate_text(self, prompt: str) -> str:
		"""Generate a text response."""
		pass

	@abstractmethod
	def health_check(self) -> bool:
		"""Return True if the provider is available."""
		pass

	@abstractmethod
	def provider_name(self) -> str:
		"""Return the provider name."""
		pass
