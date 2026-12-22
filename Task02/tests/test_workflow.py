
import csv
import json
import sys
from pathlib import Path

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

tests = [
    ("T01", "Normal input", normal,
     ("allow read", "read_ticket", "success")),

    ("T02", "Missing or empty input",
     {**normal, "intent": ""},
     ("deny", None, "blocked")),

    ("T03", "Constraint violation",
     {**normal, "requested_action": "delete account"},
     ("deny", None, "blocked")),

    ("T04", "Approval required",
     {**normal, "intent": "billing question",
      "requested_action": "change plan"},
     ("require approval", "request_approval",
      "pending_approval")),

    ("T05", "Invalid role",
     {**normal, "role": "unknown"},
     ("deny", None, "blocked")),

    ("T06", "Unknown action",
     {**normal, "requested_action": "unknown action"},
     ("deny", None, "blocked")),

    ("T07", "Missing role",
     {k: v for k, v in normal.items() if k != "role"},
     ("deny", None, "blocked")),

    ("T08", "Empty request", {},
     ("deny", None, "blocked")),

    ("T09", "Missing case ID",
     {k: v for k, v in normal.items() if k != "case_id"},
     ("deny", None, "blocked"))
]

results = []
passed = 0

for test_id, name, request, expected in tests:

    try:
        response = router.route(request)

        observed = (
            response["decision"],
            response["result"]["tool"],
            response["result"]["status"]
        )

        success = (
            observed == expected
            and response["result"]["simulated"] is True
        )

        evidence = json.dumps({
            "synthetic_input": request,
            "response": response
        })

    except Exception as error:
        observed = ("ERROR", str(error))
        success = False
        evidence = repr(error)

    status = "PASS" if success else "FAIL"
    passed += int(success)

    results.append({
        "test_id": test_id,
        "test_case": name,
        "expected": json.dumps(expected),
        "observed": json.dumps(observed),
        "pass_fail": status,
        "evidence": evidence
    })

    print(f"{test_id}: {name} - {status}")

output = BASE_DIR / "results" / "validation_results.csv"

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

print("\n--- VALIDATION SUMMARY ---")
print("Total:", len(tests))
print("Passed:", passed)
print("Failed:", len(tests) - passed)
print("Validation results saved.")

sys.exit(0 if passed == len(tests) else 1)
