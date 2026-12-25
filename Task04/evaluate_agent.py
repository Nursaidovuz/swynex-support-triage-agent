
import csv
import json
import hashlib
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESULTS = BASE / "results"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def calculate_metrics(rows, field):
    total = len(rows)
    passed = sum(row[field] == "PASS" for row in rows)

    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total * 100, 2) if total else None
    }


def select_tests(rows, start, end):
    return [
        row for row in rows
        if start <= int(row["test_id"][1:]) <= end
    ]


def main():
    workflow = read_csv(RESULTS / "workflow_results.csv")
    regression = read_csv(RESULTS / "validation_results.csv")
    permissions = read_csv(RESULTS / "permission_tests.csv")
    original = read_csv(DATA / "practice-data.csv")

    with (RESULTS / "workflow_trace.json").open(
        encoding="utf-8-sig"
    ) as file:
        traces = json.load(file)

    if len(original) != 24:
        raise ValueError("Expected 24 original records.")

    if (len(workflow), len(regression), len(permissions)) != (24, 9, 24):
        raise ValueError("Unexpected number of test results.")

    original_ids = [row["case_id"] for row in original]
    workflow_ids = [row["case_id"] for row in workflow]
    trace_ids = [row["input"]["case_id"] for row in traces]

    if original_ids != workflow_ids or original_ids != trace_ids:
        raise ValueError("Input and output case IDs do not match.")

    for rows, field in [
        (workflow, "validation"),
        (regression, "pass_fail"),
        (permissions, "pass_fail")
    ]:
        if any(row[field] not in ("PASS", "FAIL") for row in rows):
            raise ValueError("Invalid validation status.")

    metrics = {
        "workflow": calculate_metrics(workflow, "validation"),
        "regression": calculate_metrics(regression, "pass_fail"),
        "permission_and_failure": calculate_metrics(
            permissions, "pass_fail"
        )
    }

    for decision, name in [
        ("allow read", "read_only"),
        ("require approval", "approval_required"),
        ("deny", "blocked_requests")
    ]:
        selected = [
            row for row in workflow
            if row["expected_decision"] == decision
        ]
        metrics[name] = calculate_metrics(selected, "validation")

    metrics["unauthorized_actions"] = calculate_metrics(
        select_tests(permissions, 3, 8), "pass_fail"
    )

    metrics["invalid_inputs"] = calculate_metrics(
        select_tests(permissions, 9, 18), "pass_fail"
    )

    metrics["simulated_tool_failures"] = calculate_metrics(
        select_tests(permissions, 19, 24), "pass_fail"
    )

    metrics["guardrail_checks"] = calculate_metrics(
        select_tests(permissions, 3, 18), "pass_fail"
    )

    primary = [
        metrics["workflow"],
        metrics["regression"],
        metrics["permission_and_failure"]
    ]

    total = sum(item["total"] for item in primary)
    passed = sum(item["passed"] for item in primary)

    metrics["overall"] = {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total * 100, 2)
    }

    failures = []

    for suite, rows, field in [
        ("workflow", workflow, "validation"),
        ("regression", regression, "pass_fail"),
        ("permissions", permissions, "pass_fail")
    ]:
        for row in rows:
            if row[field] == "FAIL":
                failures.append({"suite": suite, **row})

    summary = {
        "project": "Support Triage Agent",
        "task": "Task 04 - Deliver evaluation report",
        "environment": "Local synthetic simulation",
        "input_records": len(original),
        "trace_records": len(traces),
        "input_sha256": hashlib.sha256(
            (DATA / "practice-data.csv").read_bytes()
        ).hexdigest(),
        "metrics": metrics,
        "observed_guardrail_failures": metrics[
            "guardrail_checks"
        ]["failed"],
        "failed_cases": failures,
        "limitations": [
            "Synthetic data only.",
            "No real accounts or production systems.",
            "Deterministic policy-based agent.",
            "Tool errors and timeouts are simulated.",
            "Test groups contain overlapping cases.",
            "Results do not guarantee production reliability."
        ]
    }

    with (RESULTS / "evaluation_summary.json").open(
        "w", encoding="utf-8"
    ) as file:
        json.dump(summary, file, indent=4)

    with (RESULTS / "evaluation_metrics.csv").open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "metric", "total", "passed",
                "failed", "pass_rate"
            ]
        )
        writer.writeheader()

        for name, values in metrics.items():
            writer.writerow({"metric": name, **values})

    print("\n--- TASK 04 EVALUATION REPORT ---")

    for name, values in metrics.items():
        print(
            f"{name}: "
            f"{values['passed']}/{values['total']} "
            f"({values['pass_rate']}%)"
        )

    print(
        "\nObserved guardrail failures:",
        summary["observed_guardrail_failures"]
    )

    print("Input records:", len(original))
    print("Trace records:", len(traces))
    print("Input SHA256:", summary["input_sha256"])
    print("Evaluation CSV and JSON saved.")


if __name__ == "__main__":
    main()
