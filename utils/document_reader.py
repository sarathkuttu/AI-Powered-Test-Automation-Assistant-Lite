from pathlib import Path

from docx import Document


class DocumentReader:
    """Reads text from a Word document."""

    @staticmethod
    def read(file_path) -> str:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found:\n{path}"
            )

        document = Document(path)

        paragraphs = []

        for paragraph in document.paragraphs:

            text = paragraph.text.strip()

            if text:
                paragraphs.append(text)

        return "\n".join(paragraphs)
if __name__ == "__main__":

    from config.settings import REQUIREMENT_DOCUMENT

    text = DocumentReader.read(
        REQUIREMENT_DOCUMENT
    )

    print(text)