from pathlib import Path
from datetime import datetime


class ReportGenerator:
    """
    Generates AI Automation Reports.
    """

    MD_REPORT = Path(
        "output/reports/execution_report.md"
    )

    HTML_REPORT = Path(
        "output/reports/execution_report.html"
    )

    def generate(
        self,
        analysis,
        ai_analysis=None,
    ):
        
        print(">>> NEW REPORT GENERATOR <<<")
        print(__file__)

        print("Generating execution report...")

        self.MD_REPORT.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # --------------------------------------------------
        # Markdown Report
        # --------------------------------------------------

        md_report = f"""# AI Automation Execution Report

## Execution Summary

Status:
{analysis["status"]}

Execution Time:
{analysis["execution_time"]}

Summary:
{analysis["summary"]}

Error:
{analysis["error"]}

"""

        if ai_analysis:

            md_report += f"""

---

# Gemini AI Failure Analysis

{ai_analysis["analysis"]}

"""

        self.MD_REPORT.write_text(
            md_report,
            encoding="utf-8",
        )

        # --------------------------------------------------
        # HTML Report
        # --------------------------------------------------

        ai_text = (
            ai_analysis["analysis"]
            if ai_analysis
            else "No issues detected."
        )

        recommendation = (
            "Review the AI Analysis."
            if analysis["status"] == "FAILED"
            else "No action required."
        )

        html_report = f"""
<!DOCTYPE html>

<html>

<head>

<title>AI Automation Report</title>

<style>

body {{
    font-family: Arial;
    background: #f5f5f5;
    margin:40px;
}}

.container {{
    background:white;
    padding:30px;
    border-radius:10px;
}}

h1 {{
    color:#1565c0;
}}

table {{
    width:100%;
    border-collapse:collapse;
}}

td {{
    border:1px solid #ddd;
    padding:10px;
}}

th {{
    background:#1565c0;
    color:white;
    padding:10px;
}}

.pass {{
    color:green;
    font-weight:bold;
}}

.fail {{
    color:red;
    font-weight:bold;
}}

pre {{
    white-space:pre-wrap;
}}

</style>

</head>

<body>

<div class="container">

<h1>AI Test Automation Report</h1>

<table>

<tr>
<th>Project</th>
<td>AI-Powered Test Automation Assistant</td>
</tr>

<tr>
<th>Status</th>
<td class="{analysis["status"].lower()}">
{analysis["status"]}
</td>
</tr>

<tr>
<th>Execution Time</th>
<td>{analysis["execution_time"]}</td>
</tr>

<tr>
<th>Summary</th>
<td>{analysis["summary"]}</td>
</tr>

<tr>
<th>Error</th>
<td>{analysis["error"]}</td>
</tr>

<tr>
<th>Features Executed</th>
<td>1</td>
</tr>

<tr>
<th>Test Cases</th>
<td>1</td>
</tr>

<tr>
<th>Passed</th>
<td>{"1" if analysis["status"]=="PASSED" else "0"}</td>
</tr>

<tr>
<th>Failed</th>
<td>{"1" if analysis["status"]=="FAILED" else "0"}</td>
</tr>

<tr>
<th>Generated On</th>
<td>{datetime.now().strftime("%d-%b-%Y %I:%M %p")}</td>
</tr>

</table>

<br>

<h2>Gemini AI Analysis</h2>

<pre>{ai_text}</pre>

<h2>Recommendation</h2>

<p>{recommendation}</p>

</div>

</body>

</html>
"""

        self.HTML_REPORT.write_text(
            html_report,
            encoding="utf-8",
        )

        print(
            f"Markdown Report : {self.MD_REPORT}"
        )

        print(
            f"HTML Report : {self.HTML_REPORT}"
        )