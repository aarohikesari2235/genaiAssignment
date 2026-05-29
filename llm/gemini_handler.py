import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


class GeminiHandler:
    """Wrapper around Google Gemini API for all LLM interactions."""

    def __init__(self, model_name: str = "gemini-2.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise EnvironmentError("GEMINI_API_KEY not found in environment variables.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        """Send a prompt to Gemini and return the text response."""
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config={"response_mime_type": "text/plain"},
            )
            return response.text.strip()
        except Exception as e:
            raise RuntimeError(f"Gemini API error: {e}")


