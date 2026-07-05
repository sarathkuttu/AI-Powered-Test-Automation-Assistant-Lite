import subprocess

from app.menu import Menu

from modules.execution.executor import Executor
from modules.requirements.requirement_service import (
    RequirementService,
)

from modules.test_design.test_scenario_service import (
    TestScenarioService,
)

from modules.test_design.test_case_service import (
    TestCaseService,
)

from modules.automation.playwright_service import (
    PlaywrightService,
)


# ---------------------------------------------
# Requirements
# ---------------------------------------------
def generate_requirements():

    service = RequirementService()

    service.generate()


# ---------------------------------------------
# Test Scenarios
# ---------------------------------------------
def generate_test_scenarios():

    service = TestScenarioService()

    service.generate()


# ---------------------------------------------
# Test Cases
# ---------------------------------------------
def generate_test_cases():

    service = TestCaseService()

    service.generate()


# ---------------------------------------------
# Playwright Automation Generation
# ---------------------------------------------
def generate_playwright():

    service = PlaywrightService()

    service.generate()


# ---------------------------------------------
# Execute Playwright - Headless
# ---------------------------------------------
def execute_playwright_headless():

    print("\nExecuting Playwright (Headless)...\n")

    subprocess.run(
        [
            "pytest",
            "tests/test_flight_booking.py",
            "-v",
            "-s",
        ]
    )


# ---------------------------------------------
# Execute Playwright - Headed
# ---------------------------------------------
def execute_playwright_headed():

    print("\nExecuting Playwright (Headed)...\n")

    subprocess.run(
        [
            "pytest",
            "tests/test_flight_booking.py",
            "--headed",
            "-v",
            "-s",
        ]
    )


# ---------------------------------------------
# Main Menu
# ---------------------------------------------
def main():

    while True:

        choice = Menu.display()

        if choice == "1":

            generate_requirements()

        elif choice == "2":

            generate_test_scenarios()

        elif choice == "3":

            generate_test_cases()

        elif choice == "4":

            generate_playwright()

        elif choice == "5":

            Executor.execute_headless()

        elif choice == "6":

            Executor.execute_headed()

        elif choice == "7":

            print("\nAI Automation Agent - Coming Soon...\n")

        elif choice == "0":

            print("\nThank you!\n")

            break

        else:

            print("\nInvalid Option. Please try again.\n")


# ---------------------------------------------
# Entry Point
# ---------------------------------------------
if __name__ == "__main__":

    main()