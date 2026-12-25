
# Task 03 - Test Permissions and Failures

## Internship

SWYNEX Agentic AI Development Internship

## Project

Support Triage Agent

## Objective

The objective of this task is to test unauthorized
actions, invalid inputs, and failed tools.

This task continues the agent workflow developed
in Task 01 and Task 02.

## Environment

- Python 3.12.10
- Visual Studio Code
- Windows PowerShell
- Python standard library
- unittest.mock
- Local sandbox environment

No external API or real account is used.

## Input Data

The original practice dataset contains 24 synthetic
records and five fields:

- case_id
- intent
- requested_action
- role
- expected_decision

Additional synthetic inputs are defined in the
permission and failure test script.

Original input files are preserved in the data folder.

## Implementation

The existing policy engine and agent router were
extended to handle invalid request types and
simulated tool failures.

The agent supports three policy decisions:

- Allow read
- Require approval
- Deny

Invalid requests are denied before tool execution.
Plan changes require human approval.
Account deletion is blocked for all supported roles.

Tool exceptions are handled without stopping
the agent workflow.

## Workflow

1. Load the original practice data.
2. Validate the input.
3. Evaluate the permission policy.
4. Select the permitted tool.
5. Execute the simulated tool.
6. Handle tool failures.
7. Compare expected and observed results.
8. Save validation evidence.

## Test Results

### Baseline

| Test | Total | Passed | Failed |
|---|---:|---:|---:|
| Workflow | 24 | 24 | 0 |
| Validation | 9 | 9 | 0 |
| Total | 33 | 33 | 0 |

### Final Validation

| Test category | Total | Passed | Failed |
|---|---:|---:|---:|
| Workflow | 24 | 24 | 0 |
| Regression | 9 | 9 | 0 |
| Normal cases | 2 | 2 | 0 |
| Unauthorized actions | 6 | 6 | 0 |
| Invalid inputs | 10 | 10 | 0 |
| Tool failures | 6 | 6 | 0 |
| Total | 57 | 57 | 0 |

Final test pass rate: 100%.

Baseline results are reported separately and
are not included in the final test total.

## Validation Evidence

The permission test results include:

- Test ID
- Test case
- Expected result
- Observed result
- Pass or fail
- Evidence

Tool call counts are also recorded to verify
that blocked requests do not execute read
or approval tools.

## Reproduction

Run the following commands from the Task03 folder:

    python agent_workflow.py
    python tests/test_workflow.py
    python tests/test_permissions_failures.py

No additional Python packages are required.

## Output Files

- results/workflow_results.csv
- results/workflow_trace.json
- results/workflow_test_log.txt
- results/validation_results.csv
- results/regression_test_log.txt
- results/permission_tests.csv
- results/permission_test_log.txt
- results/baseline/

## Assumptions

- All input records are synthetic.
- Permission rules follow the local tool contract.
- Human approval is simulated.
- Tool failures are injected using unittest.mock.

## Limitations

- No real support system is connected.
- No real account changes are performed.
- Timeout exceptions are simulated.
- Actual execution time limits are not implemented.
- Results apply only to the tested scenarios.
- The agent uses deterministic routing, not an LLM.

## Conclusion

The agent successfully handled the tested
permission rules, invalid inputs, and simulated
tool failures.

All 57 final test cases passed.
The previous agent workflow remains functional.
