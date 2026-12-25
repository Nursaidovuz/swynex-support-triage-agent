
import csv
import json
from pathlib import Path
from agent_router import AgentRouter

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "results" / "workflow_results.csv"
TRACE_FILE = BASE_DIR / "results" / "workflow_trace.json"

router = AgentRouter()

expected_routes = {
    "allow read": ("read_ticket", "success"),
    "require approval": ("request_approval", "pending_approval"),
    "deny": (None, "blocked")
}

results = []
traces = []
passed = 0

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:

    for row in csv.DictReader(file):

        request = {
            key: value for key, value in row.items()
            if key != "expected_decision"
        }

        response = router.route(request)

        expected = row["expected_decision"]
        observed = response["decision"]

        tool = response["result"]["tool"]
        status = response["result"]["status"]

        is_correct = (
            observed == expected
            and (tool, status) == expected_routes[expected]
            and response["result"]["simulated"] is True
        )

        validation = "PASS" if is_correct else "FAIL"

        if is_correct:
            passed += 1

        results.append({
            **row,
            "observed_decision": observed,
            "selected_tool": tool,
            "tool_status": status,
            "validation": validation
        })

        traces.append({
            "input": request,
            "policy_decision": observed,
            "tool_output": response["result"],
            "validation": validation
        })

        print(
            row["case_id"],
            observed,
            status,
            validation
        )

OUTPUT_FILE.parent.mkdir(exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "case_id",
            "intent",
            "requested_action",
            "role",
            "expected_decision",
            "observed_decision",
            "selected_tool",
            "tool_status",
            "validation"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

with open(TRACE_FILE, "w", encoding="utf-8") as file:
    json.dump(traces, file, indent=4)

total = len(results)

print("\n--- AGENT WORKFLOW SUMMARY ---")
print("Total:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print("Accuracy:", f"{passed / total * 100:.2f}%" if total else "N/A")
print("Workflow results saved.")
print("Workflow traces saved.")
