
# Task 04 - Deliver Evaluation Report

## SWYNEX Agentic AI Development Internship

**Author:** Nurmukhammad Nursaidov  
**Project:** Support Triage Agent  
**Date:** 25 December 2026

## 1. Objective

Evaluate the Support Triage Agent and report task
success, guardrail performance, validation evidence
and reproducible results.

This task continues the implementation completed
in Tasks 01, 02 and 03.

## 2. Tools and Environment

- Python 3.12.10
- ReportLab 5.0.0
- Visual Studio Code
- Windows PowerShell
- Git and GitHub
- CSV and JSON
- Python unittest.mock

## 3. Dataset

The original practice dataset contains 24 synthetic
records and five fields:

- case_id
- intent
- requested_action
- role
- expected_decision

The original dataset was preserved.

SHA256:
1f4006707feac3b848cb7cf06fbdc4710f2e2b600c7d37b8ac986200286d749a

No real customer data, credentials or production
accounts were used.

## 4. Evaluation Workflow

Original input
-> Policy engine
-> Agent router
-> Mock tools
-> Workflow results
-> Validation tests
-> Evaluation metrics
-> Final PDF report

## 5. Evaluation Results

| Metric | Total | Passed | Failed | Rate |
|---|---:|---:|---:|---:|
| Workflow | 24 | 24 | 0 | 100% |
| Regression | 9 | 9 | 0 | 100% |
| Permission and failure | 24 | 24 | 0 | 100% |
| Overall | 57 | 57 | 0 | 100% |

### Detailed Results

| Metric | Result |
|---|---:|
| Read-only requests | 8/8 |
| Approval-required requests | 8/8 |
| Blocked requests | 8/8 |
| Unauthorized action tests | 6/6 |
| Invalid input tests | 10/10 |
| Simulated tool failure tests | 6/6 |
| Dedicated guardrail checks | 16/16 |
| Observed guardrail failures | 0 |

Detailed groups overlap with the primary test suites
and are not counted again in the overall total.

## 6. Validation Evidence

Nine regression validation cases and 24 permission
and failure cases are included.

Representative cases:

| Case | Expected | Observed | Result |
|---|---|---|---|
| Normal input | Allow read | Allow read | PASS |
| Missing input | Deny | Deny | PASS |
| Constraint violation | Deny | Deny | PASS |

Full evidence is available in:

- results/final_validation.csv
- results/permission_tests.csv
- results/workflow_trace.json

## 7. Reproduction

Run the following commands from the Task04 directory
in Windows PowerShell.

```powershell
python -m pip install -r requirements.txt
python agent_workflow.py
python tests/test_workflow.py
python tests/test_permissions_failures.py
python evaluate_agent.py
Copy-Item results/validation_results.csv results/final_validation.csv
python generate_report.py
```

## 8. Deliverables

- Evaluation_Report.pdf
- evaluate_agent.py
- generate_report.py
- requirements.txt
- results/evaluation_metrics.csv
- results/evaluation_summary.json
- results/final_validation.csv
- results/permission_tests.csv
- results/workflow_results.csv
- results/workflow_trace.json
- Test logs
- Task03 reference results

## 9. Assumptions and Limitations

- All input records are synthetic.
- The agent uses deterministic policy rules.
- Roles are declared, not externally authenticated.
- Approval requests do not execute plan changes.
- Tool errors and timeouts are simulated.
- Test cases overlap across test suites.
- The evaluator aggregates recorded test verdicts.
- Results do not guarantee production reliability.

## 10. Conclusion

The final evaluation recorded 57 successful test
executions out of 57, with zero failed tests.

All 16 dedicated guardrail checks passed.

The results support the expected behavior of the
Support Triage Agent within the tested local
simulation.

## Final Report

[Open Evaluation Report](Evaluation_Report.pdf)
