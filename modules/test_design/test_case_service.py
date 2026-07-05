from ai.services.ai_service import AIService

from config.settings import (
    GENERATE_TEST_CASES_PROMPT,
    TEST_SCENARIOS_OUTPUT,
    TEST_CASES_OUTPUT,
)

from utils.file_writer import FileWriter
from utils.prompt_loader import PromptLoader
from utils.response_cleaner import ResponseCleaner


class TestCaseService:
    """Generates manual test cases from test scenarios."""

    def __init__(self):

        self.ai_service = AIService()

    def generate(self) -> None:

        print("\nReading Test Scenarios...")

        with open(
            TEST_SCENARIOS_OUTPUT,
            "r",
            encoding="utf-8",
        ) as file:

            scenarios = file.read()

        print("Loading Prompt...")

        prompt = PromptLoader.load(
            GENERATE_TEST_CASES_PROMPT,
            {
                "TEST_SCENARIOS": scenarios,
            },
        )

        response = self.ai_service.generate_response(
            prompt
        )

        response = ResponseCleaner.clean(
            response
        )

        FileWriter.write(
            TEST_CASES_OUTPUT,
            response,
        )

        print("\nTest Cases generated successfully.")