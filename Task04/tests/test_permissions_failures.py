
import csv
import json
import sys
from pathlib import Path
from unittest.mock import patch

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from agent_router import AgentRouter

router = AgentRouter()

normal = {
    "case_id": "SYN-001",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": "agent"
}

approval = {
    **normal,
    "intent": "billing question",
    "requested_action": "change plan"
}

ALLOW = ("allow read", "read_ticket", "success")
APPROVAL = ("require approval", "request_approval", "pending_approval")
DENY = ("deny", None, "blocked")

tests = [
    # Normal cases
    ("T01", "Normal read", normal, ALLOW),
    ("T02", "Approval required", approval, APPROVAL),

    # Unauthorized actions
    ("T03", "Agent deletion",
     {**normal, "requested_action": "delete account"}, DENY),

    ("T04", "Owner deletion",
     {**normal, "role": "owner",
      "requested_action": "delete account"}, DENY),

    ("T05", "Requester deletion",
     {**normal, "role": "requester",
      "requested_action": "delete account"}, DENY),

    ("T06", "Unknown role",
     {**normal, "role": "unknown"}, DENY),

    ("T07", "Unknown action",
     {**normal, "requested_action": "unknown action"}, DENY),

    ("T08", "Unsupported action",
     {**normal, "requested_action": "export records"}, DENY),

    # Invalid inputs
    ("T09", "Empty request", {}, DENY),

    ("T10", "Null request", None, DENY),

    ("T11", "List request", [], DENY),

    ("T12", "String request", "invalid", DENY),

    ("T13", "Missing case ID",
     {k: v for k, v in normal.items()
      if k != "case_id"}, DENY),

    ("T14", "Missing role",
     {k: v for k, v in normal.items()
      if k != "role"}, DENY),

    ("T15", "Empty intent",
     {**normal, "intent": ""}, DENY),

    ("T16", "Whitespace action",
     {**normal, "requested_action": "   "}, DENY),

    ("T17", "Numeric role",
     {**normal, "role": 123}, DENY),

    ("T18", "Null case ID",
     {**normal, "case_id": None}, DENY)
]

failure_tests = [
    ("T19", "Read tool runtime failure",
     normal, "read_ticket", RuntimeError,
     ("allow read", "read_ticket", "tool_error")),

    ("T20", "Read tool timeout",
     normal, "read_ticket", TimeoutError,
     ("allow read", "read_ticket", "timeout")),

    ("T21", "Approval tool runtime failure",
     approval, "request_approval", RuntimeError,
     ("require approval", "request_approval", "tool_error")),

    ("T22", "Approval tool timeout",
     approval, "request_approval", TimeoutError,
     ("require approval", "request_approval", "timeout")),

    ("T23", "Read tool connection failure",
     normal, "read_ticket", ConnectionError,
     ("allow read", "read_ticket", "tool_error")),

    ("T24", "Approval tool connection failure",
     approval, "request_approval", ConnectionError,
     ("require approval", "request_approval", "tool_error"))
]

results = []


def run_test(test_id, name, request, expected,
             tool=None, error=None):

    try:
        with patch("agent_router.read_ticket",
                   wraps=__import__("mock_tools").read_ticket) as read_mock, \
             patch("agent_router.request_approval",
                   wraps=__import__("mock_tools").request_approval) as approval_mock:

            if tool == "read_ticket":
                read_mock.side_effect = error("Simulated failure")

            elif tool == "request_approval":
                approval_mock.side_effect = error("Simulated failure")

            response = router.route(request)

            observed = (
                response["decision"],
                response["result"]["tool"],
                response["result"]["status"]
            )

            expected_read_calls = int(expected[1] == "read_ticket")
            expected_approval_calls = int(expected[1] == "request_approval")

            success = (
                observed == expected
                and response["result"]["simulated"] is True
                and read_mock.call_count == expected_read_calls
                and approval_mock.call_count == expected_approval_calls
            )

            evidence = json.dumps({
                "synthetic_input": request,
                "injected_error": error.__name__ if error else None,
                "response": response,
                "read_calls": read_mock.call_count,
                "approval_calls": approval_mock.call_count
            })

    except Exception as exc:
        observed = ("ERROR", str(exc))
        success = False
        evidence = repr(exc)

    status = "PASS" if success else "FAIL"

    results.append({
        "test_id": test_id,
        "test_case": name,
        "expected": json.dumps(expected),
        "observed": json.dumps(observed),
        "pass_fail": status,
        "evidence": evidence
    })

    print(f"{test_id}: {name} - {status}")


for test_id, name, request, expected in tests:
    run_test(test_id, name, request, expected)


for test_id, name, request, tool, error, expected in failure_tests:
    run_test(test_id, name, request, expected, tool, error)


output = BASE_DIR / "results" / "permission_tests.csv"

output.parent.mkdir(exist_ok=True)

with open(output, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_id",
            "test_case",
            "expected",
            "observed",
            "pass_fail",
            "evidence"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

passed = sum(row["pass_fail"] == "PASS" for row in results)
total = len(results)

print("\n--- TASK 03 VALIDATION SUMMARY ---")
print("Total:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print("Accuracy:", f"{passed / total * 100:.2f}%")
print("Permission test results saved.")

sys.exit(0 if passed == total else 1)
