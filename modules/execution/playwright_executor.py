import subprocess
from pathlib import Path

from config.settings import (
    TESTS_DIR,
    TEST_FILE,
)

from modules.ai_agent.agent import (
    AIAutomationAgent,
)


class PlaywrightExecutor:
    """
    Executes Playwright automation and
    sends the execution result to the AI Agent.
    """

    def execute(self, headed=False):

        print("\n==========================================")
        print("Executing Playwright Automation...")
        print("==========================================\n")

        test_file = Path(TESTS_DIR) / TEST_FILE

        if not test_file.exists():

            print("\nTest file not found.")

            return

        command = [
            "pytest",
            str(test_file),
            "-v",
            "-s",
        ]

        if headed:

            command.append("--headed")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        # Print pytest output to console
        print(result.stdout)

        if result.stderr:
            print(result.stderr)

        execution_result = {

            "status": (
                "PASSED"
                if result.returncode == 0
                else "FAILED"
            ),

            "execution_time": "N/A",

            "return_code": result.returncode,

            "stdout": result.stdout,

            "stderr": result.stderr,

            "error": (
                None
                if result.returncode == 0
                else (
                    result.stderr.strip()
                    if result.stderr
                    else "Automation execution failed."
                )
            ),

            "summary": (
                "Playwright automation executed successfully."
                if result.returncode == 0
                else "Playwright automation execution failed."
            ),

            # Will be populated later when Screenshot Manager
            # passes the screenshot path to the executor.
            "screenshot": None,
        }

        print("\nLaunching AI Automation Agent...\n")

        agent = AIAutomationAgent()

        agent.execute(execution_result)

        print("\n==========================================")

        if result.returncode == 0:

            print("Automation executed successfully.")

        else:

            print("Automation execution failed.")

        print("==========================================\n")