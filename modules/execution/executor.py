from modules.execution.playwright_executor import (
    PlaywrightExecutor,
)


class Executor:
    """
    Central execution controller.
    """

    @staticmethod
    def execute_headless():

        PlaywrightExecutor().execute(
            headed=False
        )

    @staticmethod
    def execute_headed():

        PlaywrightExecutor().execute(
            headed=True
        )