from pathlib import Path


class FileWriter:
    """Utility class to write content to files."""

    @staticmethod
    def write(
        file_path,
        content,
    ) -> None:

        path = Path(file_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            path,
            "w",
            encoding="utf-8",
        ) as file:

            file.write(content)

            if not content.endswith("\n"):
                file.write("\n")

        print(f"\nFile saved successfully:\n{path}")

