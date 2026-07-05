from pathlib import Path
from dotenv import load_dotenv

# -----------------------------------------
# Load Environment Variables
# -----------------------------------------

load_dotenv()

# -----------------------------------------
# Project Root
# -----------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# -----------------------------------------
# Input
# -----------------------------------------

REQUIREMENT_DOCUMENT = (
    PROJECT_ROOT / "input" / "requirement.docx"
)

# -----------------------------------------
# Prompt Files
# -----------------------------------------

GENERATE_REQUIREMENTS_PROMPT = (
    PROJECT_ROOT / "prompts" / "generate_requirements.md"
)

GENERATE_TEST_SCENARIOS_PROMPT = (
    PROJECT_ROOT / "prompts" / "generate_test_scenarios.md"
)

GENERATE_TEST_CASES_PROMPT = (
    PROJECT_ROOT / "prompts" / "generate_test_cases.md"
)

GENERATE_PLAYWRIGHT_PROMPT = (
    PROJECT_ROOT / "prompts" / "generate_playwright.md"
)

# -----------------------------------------
# Output Files
# -----------------------------------------

REQUIREMENTS_OUTPUT = (
    PROJECT_ROOT
    / "output"
    / "requirements"
    / "requirements.md"
)

TEST_SCENARIOS_OUTPUT = (
    PROJECT_ROOT
    / "output"
    / "test_scenarios"
    / "test_scenarios.md"
)

TEST_CASES_OUTPUT = (
    PROJECT_ROOT
    / "output"
    / "test_cases"
    / "test_cases.md"
)

PLAYWRIGHT_OUTPUT = (
    PROJECT_ROOT
    / "output"
    / "automation"
    / "tests"
)

# -----------------------------------------
# Test Execution
# -----------------------------------------

TESTS_DIR = "tests"

TEST_FILE = "test_flight_booking.py"

REPORT_DIR = (
    PROJECT_ROOT
    / "output"
    / "reports"
)

# -----------------------------------------
# Screenshot Configuration
# -----------------------------------------

SCREENSHOT_DIR = (
    PROJECT_ROOT
    / "output"
    / "screenshots"
)

SCREENSHOT_FEATURE = "flight_booking"