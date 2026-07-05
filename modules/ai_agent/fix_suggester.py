class FixSuggester:
    """
    Suggests possible fixes for automation failures.
    """

    def suggest(self, analysis):

        print("\nGenerating fix suggestion...")

        status = analysis.get("status")

        if status == "PASSED":

            return {
                "recommendation": "No issues detected."
            }

        error = analysis.get("error")

        recommendation = (
            "Review Playwright locator, page load timing, "
            "and assertion logic."
        )

        if error and "Timeout" in error:

            recommendation = (
                "Timeout detected. "
                "Verify locator, increase timeout if required, "
                "or wait for the page to load."
            )

        elif error and "Locator" in error:

            recommendation = (
                "Locator issue detected. "
                "Verify the locator using Playwright Codegen."
            )

        return {
            "recommendation": recommendation
        }