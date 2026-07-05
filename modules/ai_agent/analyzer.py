class Analyzer:
    """
    Analyzer

    Responsible for analyzing Playwright execution results.
    """

    def analyze(self, execution_result):

        print("Analyzing execution result...")

        analysis = {

            "status": execution_result.get("status"),

            "execution_time": execution_result.get(
                "execution_time"
            ),

            "return_code": execution_result.get(
                "return_code"
            ),

            "stdout": execution_result.get(
                "stdout"
            ),

            "stderr": execution_result.get(
                "stderr"
            ),

            "error": execution_result.get(
                "error"
            ),

            "summary": execution_result.get(
                "summary"
            ),
        }

        return analysis