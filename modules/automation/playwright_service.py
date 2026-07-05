from ai.services.ai_service import AIService

from config.settings import (
    GENERATE_PLAYWRIGHT_PROMPT,
    PLAYWRIGHT_OUTPUT,
    TEST_CASES_OUTPUT,
)

from utils.file_writer import FileWriter
from utils.prompt_loader import PromptLoader
from utils.response_cleaner import ResponseCleaner


class PlaywrightService:
    """Generates Playwright automation."""

    def __init__(self):

        self.ai_service = AIService()

    def generate(self) -> None:

        print("\nReading Test Cases...")

        with open(
            TEST_CASES_OUTPUT,
            "r",
            encoding="utf-8",
        ) as file:

            test_cases = file.read()

        print("Loading Prompt...")

        prompt = PromptLoader.load(
            GENERATE_PLAYWRIGHT_PROMPT,
            {
                "TEST_CASES": test_cases,
            },
        )

        response = self.ai_service.generate_response(
            prompt
        )

        response = ResponseCleaner.clean(
            response
        )

        output_file = (
            PLAYWRIGHT_OUTPUT
            / "test_flight_booking.py"
        )

        FileWriter.write(
            output_file,
            response,
        )

        print(
            "\nPlaywright script generated successfully."
        )