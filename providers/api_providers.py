import os
import json
import urllib.request
import urllib.error
from .base import BaseProvider


class GeminiProvider(BaseProvider):
    """Google Gemini API Provider."""

    def __init__(self, model_name: str = "gemini-1.5-pro", api_key: str = None):
        super().__init__(model_name)
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")

    def generate_response(self, prompt: str) -> str:
        if not self.api_key:
            return "ERROR: GEMINI_API_KEY environment variable not set."

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model_name}:generateContent?key={self.api_key}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}]
        }
        headers = {"Content-Type": "application/json"}

        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
            with urllib.request.urlopen(req, timeout=30) as resp:
                res_json = json.loads(resp.read().decode("utf-8"))
                return res_json["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            return f"ERROR querying Gemini API: {str(e)}"


class OpenAIProvider(BaseProvider):
    """OpenAI API Provider."""

    def __init__(self, model_name: str = "gpt-4o", api_key: str = None):
        super().__init__(model_name)
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

    def generate_response(self, prompt: str) -> str:
        if not self.api_key:
            return "ERROR: OPENAI_API_KEY environment variable not set."

        url = "https://api.openai.com/v1/chat/completions"
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.0,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
            with urllib.request.urlopen(req, timeout=30) as resp:
                res_json = json.loads(resp.read().decode("utf-8"))
                return res_json["choices"][0]["message"]["content"]
        except Exception as e:
            return f"ERROR querying OpenAI API: {str(e)}"


class AnthropicProvider(BaseProvider):
    """Anthropic Claude API Provider."""

    def __init__(self, model_name: str = "claude-3-5-sonnet-20241022", api_key: str = None):
        super().__init__(model_name)
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")

    def generate_response(self, prompt: str) -> str:
        if not self.api_key:
            return "ERROR: ANTHROPIC_API_KEY environment variable not set."

        url = "https://api.anthropic.com/v1/messages"
        payload = {
            "model": self.model_name,
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}],
        }
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
            with urllib.request.urlopen(req, timeout=30) as resp:
                res_json = json.loads(resp.read().decode("utf-8"))
                return res_json["content"][0]["text"]
        except Exception as e:
            return f"ERROR querying Anthropic API: {str(e)}"


class OllamaProvider(BaseProvider):
    """Local Ollama Provider."""

    def __init__(self, model_name: str = "llama3", base_url: str = "http://localhost:11434"):
        super().__init__(model_name)
        self.base_url = base_url.rstrip("/")

    def generate_response(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
        }
        headers = {"Content-Type": "application/json"}

        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
            with urllib.request.urlopen(req, timeout=60) as resp:
                res_json = json.loads(resp.read().decode("utf-8"))
                return res_json.get("response", "")
        except Exception as e:
            return f"ERROR querying Ollama: {str(e)}"
