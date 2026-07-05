from ai.services.ai_service import AIService

from config.settings import (
    GENERATE_TEST_SCENARIOS_PROMPT,
    REQUIREMENTS_OUTPUT,
    TEST_SCENARIOS_OUTPUT,
)

from utils.file_writer import FileWriter
from utils.prompt_loader import PromptLoader
from utils.response_cleaner import ResponseCleaner


class TestScenarioService:
    """Generates test scenarios from functional requirements."""

    def __init__(self):

        self.ai_service = AIService()

    def generate(self) -> None:

        print("\nReading Functional Requirements...")

        with open(
            REQUIREMENTS_OUTPUT,
            "r",
            encoding="utf-8",
        ) as file:

            requirements = file.read()

        print("Loading Prompt...")

        prompt = PromptLoader.load(
            GENERATE_TEST_SCENARIOS_PROMPT,
            {
                "FUNCTIONAL_REQUIREMENTS": requirements,
            },
        )

        response = self.ai_service.generate_response(
            prompt
        )

        response = ResponseCleaner.clean(
            response
        )

        FileWriter.write(
            TEST_SCENARIOS_OUTPUT,
            response,
        )

        print("\nTest Scenarios generated successfully.")