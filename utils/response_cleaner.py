import re


class ResponseCleaner:
    """Cleans AI responses."""

    @staticmethod
    def clean(response: str) -> str:

        response = re.sub(
            r"^```[a-zA-Z]*",
            "",
            response,
            flags=re.MULTILINE,
        )

        response = re.sub(
            r"```$",
            "",
            response,
            flags=re.MULTILINE,
        )

        return response.strip()