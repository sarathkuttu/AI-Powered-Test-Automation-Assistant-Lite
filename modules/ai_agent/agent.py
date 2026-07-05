from modules.ai_agent.analyzer import Analyzer
from modules.ai_agent.report_generator import ReportGenerator
from modules.ai_agent.fix_suggester import FixSuggester
from modules.ai_agent.ai_failure_analyzer import AIFailureAnalyzer


class AIAutomationAgent:
    """
    AI Automation Agent

    Responsible for:
    - Analyze execution
    - Invoke Gemini on failures
    - Generate report
    - Suggest fixes
    """

    def __init__(self):

        self.analyzer = Analyzer()
        self.report_generator = ReportGenerator()
        self.fix_suggester = FixSuggester()
        self.ai_failure_analyzer = AIFailureAnalyzer()

    def execute(self, execution_result):

        print("\n========== AI Automation Agent ==========\n")

        # Analyze Playwright execution
        analysis = self.analyzer.analyze(
            execution_result
        )

        print(f"Analysis Status: {analysis['status']}")

        ai_analysis = None

        print("Checking failure condition...")

        # Invoke Gemini only when the test has failed
        if analysis["status"].strip().upper() == "FAILED":

            print("Failure detected.")
            print("Running Gemini Failure Analysis...")

            try:

                ai_analysis = self.ai_failure_analyzer.analyze(
                    analysis
                )

                print("Gemini Analysis Completed.")

            except Exception as e:

                print(f"Gemini Error: {e}")

                raise

        # Rule-based recommendation
        recommendation = self.fix_suggester.suggest(
            analysis
        )

        # Generate final report
        self.report_generator.generate(
            analysis,
            ai_analysis
        )

        print("\nRecommendation:")
        print(recommendation["recommendation"])

        print("\n========== AI Analysis Completed ==========\n")