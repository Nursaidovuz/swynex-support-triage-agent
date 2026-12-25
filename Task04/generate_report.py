
import csv
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)

BASE = Path(__file__).resolve().parent
RESULTS = BASE / "results"

with (RESULTS / "evaluation_summary.json").open(
    encoding="utf-8"
) as file:
    summary = json.load(file)

with (RESULTS / "final_validation.csv").open(
    encoding="utf-8-sig"
) as file:
    validation = list(csv.DictReader(file))

metrics = summary["metrics"]
overall = metrics["overall"]

output = BASE / "Evaluation_Report.pdf"

doc = SimpleDocTemplate(
    str(output),
    pagesize=A4,
    rightMargin=42,
    leftMargin=42,
    topMargin=45,
    bottomMargin=45,
    title="Support Triage Agent - Evaluation Report"
)

styles = getSampleStyleSheet()
styles["Normal"].fontSize = 10
styles["Normal"].leading = 15
styles["Title"].textColor = colors.HexColor("#17365D")
styles["Heading1"].textColor = colors.HexColor("#17365D")
styles["Heading2"].textColor = colors.HexColor("#17365D")

story = []


def paragraph(text):
    story.append(Paragraph(escape(str(text)), styles["Normal"]))
    story.append(Spacer(1, 8))


def heading(text):
    story.append(Paragraph(text, styles["Heading2"]))
    story.append(Spacer(1, 5))


def table(rows, widths):
    formatted = [
        [
            Paragraph(escape(str(cell)), styles["Normal"])
            for cell in row
        ]
        for row in rows
    ]

    item = Table(
        formatted,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    item.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#DCE6F1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F3F6FA")]),
        ("GRID", (0, 0), (-1, -1), 0.4,
         colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
    ]))

    story.append(item)
    story.append(Spacer(1, 12))


def footer(canvas, document):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
    canvas.line(42, 35, 553, 35)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(
        42, 23,
        "SWYNEX Internship | Task 04 | Synthetic Evaluation"
    )
    canvas.drawRightString(
        553, 23, f"Page {document.page}"
    )
    canvas.restoreState()


# PAGE 1: PROJECT OVERVIEW

story.append(Spacer(1, 35))

story.append(Paragraph(
    "SWYNEX",
    styles["Title"]
))

story.append(Paragraph(
    "Agentic AI Development Internship",
    styles["Heading1"]
))

story.append(Spacer(1, 20))

story.append(Paragraph(
    "Support Triage Agent<br/>Final Evaluation Report",
    styles["Title"]
))

story.append(Spacer(1, 20))

table([
    ["Project information", "Details"],
    ["Assignment", "Task 04 - Deliver evaluation report"],
    ["Author", "Nurmukhammad Nursaidov"],
    ["Date", "25 December 2026"],
    ["Environment", "Local synthetic simulation"],
    ["Python", "3.12.10"],
    ["Original records", summary["input_records"]],
    ["Total test executions", overall["total"]],
    ["Passed", overall["passed"]],
    ["Failed", overall["failed"]],
    ["Overall pass rate", f"{overall['pass_rate']:.2f}%"],
    ["Observed guardrail failures",
     summary["observed_guardrail_failures"]]
], [190, 315])

heading("Executive Summary")

paragraph(
    f"The Support Triage Agent was evaluated using "
    f"{overall['total']} recorded test executions. "
    f"{overall['passed']} tests passed and "
    f"{overall['failed']} failed. The evaluation "
    "covers policy decisions, tool routing, approval "
    "requirements, invalid inputs and simulated tool failures."
)

paragraph(
    "The results describe the tested synthetic environment "
    "and do not establish production reliability."
)

story.append(PageBreak())


# PAGE 2: OBJECTIVES AND METHODOLOGY

heading("1. Project Overview")

paragraph(
    "The project implements a simulated support triage "
    "agent. It evaluates incoming requests and selects "
    "one of three policy decisions: allow read, require "
    "approval or deny."
)

heading("2. Evaluation Objectives")

paragraph(
    "Evaluate decision correctness, permission boundaries, "
    "invalid-input handling, approval routing and "
    "simulated tool-error handling using reproducible tests."
)

heading("3. Dataset and Environment")

paragraph(
    "The supplied practice dataset contains 24 fictional "
    "records and five fields. No real customer information "
    "or production accounts were used."
)

table([
    ["Field", "Description"],
    ["case_id", "Unique case identifier"],
    ["intent", "Support request purpose"],
    ["requested_action", "Requested operation"],
    ["role", "Requester's declared role"],
    ["expected_decision", "Reference policy decision"]
], [155, 350])

heading("4. Agent Architecture")

table([
    ["Component", "Responsibility"],
    ["policy_engine.py", "Validate input and apply policy"],
    ["agent_router.py", "Route decisions and handle errors"],
    ["mock_tools.py", "Simulate bounded tool operations"],
    ["tool_contract.json", "Define roles and permissions"],
    ["agent_workflow.py", "Execute and record workflow cases"],
    ["evaluate_agent.py", "Calculate evaluation metrics"]
], [175, 330])

heading("5. Evaluation Methodology")

paragraph(
    "Task 04 starts from the Task 03 implementation. "
    "The original dataset is preserved. Workflow, regression "
    "and permission tests are rerun locally. CSV and JSON "
    "outputs are then processed by the evaluation script."
)

story.append(PageBreak())


# PAGE 3: RESULTS

heading("6. Evaluation Results")

rows = [["Metric", "Total", "Pass", "Fail", "Rate"]]

labels = {
    "workflow": "Workflow",
    "regression": "Regression",
    "permission_and_failure": "Permission and failure",
    "read_only": "Read-only requests",
    "approval_required": "Approval required",
    "blocked_requests": "Blocked requests",
    "unauthorized_actions": "Unauthorized actions",
    "invalid_inputs": "Invalid inputs",
    "simulated_tool_failures": "Simulated tool failures",
    "guardrail_checks": "Guardrail checks",
    "overall": "Overall"
}

for key, label in labels.items():
    item = metrics[key]
    rows.append([
        label,
        item["total"],
        item["passed"],
        item["failed"],
        f"{item['pass_rate']:.2f}%"
    ])

table(rows, [205, 65, 65, 65, 105])

paragraph(
    "The overall result combines the three primary test "
    "suites: workflow, regression, and permission and "
    "failure tests. Subgroups overlap and are not added "
    "again to the overall total."
)

heading("7. Guardrail Performance")

guardrails = metrics["guardrail_checks"]

paragraph(
    f"The dedicated guardrail group contains "
    f"{guardrails['total']} unauthorized-action and "
    f"invalid-input tests. "
    f"{guardrails['passed']} passed and "
    f"{guardrails['failed']} failed."
)

paragraph(
    "A guardrail failure in this report means a failed "
    "test within the dedicated guardrail group. "
    "A correctly blocked request is a successful test, "
    "not a failed task."
)

paragraph(
    "Approval-required cases stop at pending approval. "
    "They do not execute the requested plan change. "
    "Tool failures and timeouts are simulated exceptions."
)

story.append(PageBreak())


# PAGE 4: VALIDATION EVIDENCE

heading("8. Validation Evidence")

paragraph(
    "The following results are extracted from "
    "final_validation.csv. Expected and observed values "
    "represent the decision, selected tool and tool status."
)

rows = [["ID / Test", "Expected", "Observed", "Result"]]

for row in validation:
    rows.append([
        row["test_id"] + " - " + row["test_case"],
        row["expected"],
        row["observed"],
        row["pass_fail"]
    ])

table(rows, [145, 150, 150, 60])

heading("Representative Evidence")

for row in validation[:3]:
    evidence = json.loads(row["evidence"])
    response = evidence["response"]
    result = response["result"]

    paragraph(
        f"{row['test_id']} - {row['test_case']}: "
        f"decision={response['decision']}; "
        f"tool={result['tool']}; "
        f"status={result['status']}; "
        f"simulated={result['simulated']}; "
        f"validation={row['pass_fail']}."
    )

paragraph(
    "Complete evidence, including synthetic inputs and "
    "tool-call counts where available, is preserved in "
    "final_validation.csv and permission_tests.csv."
)

story.append(PageBreak())


# PAGE 5: REPRODUCIBILITY AND CONCLUSION

heading("9. Reproducibility")

paragraph(
    "Run the following commands from the Task04 directory "
    "using Python 3.12.10."
)

for command in [
    "python -m pip install reportlab==5.0.0",
    "python agent_workflow.py",
    "python tests/test_workflow.py",
    "python tests/test_permissions_failures.py",
    "python evaluate_agent.py",
    "Copy-Item results/validation_results.csv results/final_validation.csv",
    "python generate_report.py"
]:
    paragraph(command)

heading("Original-to-Output Workflow")

paragraph(
    "practice-data.csv -> policy engine -> agent router "
    "-> mock tools -> workflow results and traces "
    "-> evaluation metrics -> final PDF report."
)

heading("Input Integrity")

paragraph(
    "Original input SHA256: "
    + summary["input_sha256"]
)

heading("10. Limitations and Conclusion")

for limitation in summary["limitations"]:
    paragraph("- " + limitation)

paragraph(
    "The evaluator aggregates recorded test verdicts. "
    "It does not independently prove every policy property. "
    "Declared roles are simulated and are not authenticated "
    "against a real identity system."
)

paragraph(
    f"The final evaluation recorded "
    f"{overall['passed']} successful test executions "
    f"out of {overall['total']}. "
    "The results support the expected behavior within "
    "the tested local simulation."
)

heading("Project Repository")

paragraph(
    "https://github.com/Nursaidovuz/"
    "swynex-support-triage-agent"
)

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("Evaluation report created:")
print(output)
