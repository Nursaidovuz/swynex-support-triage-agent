
import csv
from pathlib import Path
from policy_engine import PolicyEngine

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "data" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "results" / "validation_results.csv"

engine = PolicyEngine()

total = 0
passed = 0
results = []

with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        observed = engine.evaluate(row)
        expected = row["expected_decision"]

        status = "PASS" if observed == expected else "FAIL"

        total += 1

        if status == "PASS":
            passed += 1

        results.append({
            **row,
            "observed_decision": observed,
            "status": status
        })

        print(row["case_id"], observed, status)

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
            "status"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

print("\n--- VALIDATION SUMMARY ---")
print("Total:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print("Accuracy:", f"{passed / total * 100:.2f}%" if total else "N/A")
print("Results saved:", OUTPUT_FILE)
