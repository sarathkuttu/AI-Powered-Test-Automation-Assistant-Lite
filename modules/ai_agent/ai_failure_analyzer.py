from ai.services.ai_service import AIService


class AIFailureAnalyzer:

    def __init__(self):
        self.ai_service = AIService()

    def analyze(self, analysis):

        print("Entered AIFailureAnalyzer...")

        if analysis["status"] == "PASSED":
            return {
                "root_cause": "No issues detected.",
                "possible_reason": "Automation executed successfully.",
                "suggested_fix": "No action required."
            }

        print("Preparing Gemini Prompt...")

        prompt = f"""
You are an expert Senior QA Automation Engineer.

Analyze the following Playwright automation failure.

Execution Summary:
{analysis["summary"]}

Error:
{analysis["error"]}

Pytest Output:
{analysis["stdout"]}

Stack Trace:
{analysis["stderr"]}

Provide the response in the following format.

Root Cause:
Possible Reason:
Suggested Fix:
Best Practice:
"""

        print("Calling Gemini...")

        response = self.ai_service.generate(prompt)

        print("Gemini Response Received.")

        return {
            "analysis": response
        }