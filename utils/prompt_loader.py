from pathlib import Path


class PromptLoader:
    """Loads prompt templates and replaces placeholders."""

    @staticmethod
    def load(
        prompt_file,
        replacements=None,
    ) -> str:

        prompt = Path(prompt_file).read_text(
            encoding="utf-8",
        )

        if replacements:

            for key, value in replacements.items():

                prompt = prompt.replace(
                    f"{{{{{key}}}}}",
                    value,
                )

        return prompt