from ai.services.ai_service import AIService

from config.settings import (
    GENERATE_REQUIREMENTS_PROMPT,
    REQUIREMENT_DOCUMENT,
    REQUIREMENTS_OUTPUT,
)

from utils.document_reader import DocumentReader
from utils.file_writer import FileWriter
from utils.prompt_loader import PromptLoader
from utils.response_cleaner import ResponseCleaner


class RequirementService:
    """Generates functional requirements from a requirement document."""

    def __init__(self):

        self.ai_service = AIService()

    def generate(self) -> None:

        print("\nReading Requirement Document...")

        requirement = DocumentReader.read(
            REQUIREMENT_DOCUMENT
        )

        print("Loading Prompt...")

        prompt = PromptLoader.load(
            GENERATE_REQUIREMENTS_PROMPT,
            {
                "REQUIREMENT": requirement,
            },
        )

        response = self.ai_service.generate_response(
            prompt
        )

        response = ResponseCleaner.clean(
            response
        )

        FileWriter.write(
            REQUIREMENTS_OUTPUT,
            response,
        )

        print("\nRequirements generated successfully.")