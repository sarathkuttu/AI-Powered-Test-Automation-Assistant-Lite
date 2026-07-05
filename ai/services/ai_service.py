import os
from urllib import response

from dotenv import load_dotenv
from google import genai


load_dotenv()


class AIService:
    """Handles communication with Gemini."""

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found in .env file."
            )

        self.client = genai.Client(
            api_key=api_key,
        )

        self.model = "gemini-2.5-flash"

    def generate(
    self,
    prompt: str,
) -> str:
     """
    Sends a prompt to Gemini and returns the response.
     """

     print("\nGenerating AI Response...")

     response = self.client.models.generate_content(
        model=self.model,
        contents=prompt,
    )

     return response.text.strip()


def generate_response(
    self,
    prompt: str,
) -> str:
    """
    Backward compatibility for existing modules.
    """

    return self.generate(prompt)
    
if __name__ == "__main__":

    service = AIService()

    response = service.generate_response(
        "Say Hello in one sentence."
    )

    print(response)