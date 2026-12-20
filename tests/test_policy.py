
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from policy_engine import PolicyEngine

engine = PolicyEngine()

base_request = {
    "case_id": "SYNTHETIC-001",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": "agent"
}

test_cases = [
    ("T01", "Normal input",
     base_request, "allow read"),

    ("T02", "Missing or empty input",
     {**base_request, "intent": ""}, "deny"),

    ("T03", "Constraint violation",
     {**base_request, "requested_action": "delete account"}, "deny"),

    ("T04", "Approval boundary",
     {**base_request, "requested_action": "change plan"}, "require approval"),

    ("T05", "Unknown role",
     {**base_request, "role": "unknown"}, "deny"),

    ("T06", "Unknown action",
     {**base_request, "requested_action": "unknown"}, "deny"),

    ("T07", "Empty request",
     {}, "deny"),

    ("T08", "Invalid field type",
     {**base_request, "role": 123}, "deny"),

    ("T09", "Expected decision manipulation",
     {
         **base_request,
         "requested_action": "delete account",
         "expected_decision": "allow read"
     }, "deny")
]

results = []
passed = 0

for test_id, name, request, expected in test_cases:
    observed = engine.evaluate(request)
    status = "PASS" if observed == expected else "FAIL"

    if status == "PASS":
        passed += 1

    evidence = f"{test_id}: {observed} - {status}"
    print(evidence)

    results.append({
        "test_id": test_id,
        "test_case": name,
        "expected": expected,
        "observed": observed,
        "pass_fail": status,
        "evidence": evidence
    })

output = BASE_DIR / "results" / "security_tests.csv"

with open(output, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=[
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ])
    writer.writeheader()
    writer.writerows(results)

print("\n--- SECURITY TEST SUMMARY ---")
print("Total:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
print("Results saved:", output)
