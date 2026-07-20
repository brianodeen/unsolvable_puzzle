from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Abstract base class for LLM API integration."""

    def __init__(self, model_name: str):
        self.model_name = model_name

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Submit prompt to the LLM model and return text response."""
        pass
