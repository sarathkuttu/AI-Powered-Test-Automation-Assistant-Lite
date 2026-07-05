from pathlib import Path

from config.settings import (
    SCREENSHOT_DIR,
    SCREENSHOT_FEATURE,
)


class ScreenshotManager:
    """
    Handles Playwright screenshots.

    Every feature gets its own screenshot folder.

    Example:
    output/
        screenshots/
            flight_booking/
                01_Homepage.png
                02_Origin_Selected.png
    """

    def __init__(self):

        self.feature_directory = (
            Path(SCREENSHOT_DIR)
            / SCREENSHOT_FEATURE
        )

        self.feature_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def capture(
        self,
        page,
        file_name,
    ):

        screenshot_path = (
            self.feature_directory
            / f"{file_name}.png"
        )

        page.screenshot(
            path=str(screenshot_path),
            full_page=True
        )

        print(
            f"Screenshot Saved : {screenshot_path}"
        )

        return str(screenshot_path)

    def get_feature_directory(self):

        return str(
            self.feature_directory
        )