
# Support Triage Agent

## SWYNEX Agentic AI Development Internship

### Task 01 - Define Bounded Tools

## Project Overview

This project implements a rule-based policy engine
for a simulated support triage agent.

The goal is to define safe tool permissions,
read-only access, and human approval boundaries.

## Technologies

- Python 3.12.10
- JSON
- CSV
- Visual Studio Code

## Tool Contract

| Tool | Access | Decision |
|---|---|---|
| read_ticket | Read-only | Allow read |
| change_plan | Approval required | Require approval |
| delete_account | Blocked | Deny |

## Security Rules

- Unknown roles are denied.
- Unknown actions are denied.
- Missing or empty required fields are denied.
- Invalid field types are denied.
- Account deletion is prohibited.
- Plan changes require human approval.
- Expected decisions are used only for validation.

## Project Structure

- data/ - Original synthetic input files
- tests/ - Additional security tests
- results/ - Validation results
- tool_contract.json - Tool permissions
- policy_engine.py - Policy evaluation
- main.py - Dataset validation
- README.md - Project documentation

## Workflow

1. Load the tool contract.
2. Read the original practice dataset.
3. Validate required input fields.
4. Check the user role and requested action.
5. Generate a policy decision.
6. Compare expected and observed decisions.
7. Save validation evidence.

## How to Run

No external Python packages are required.

Run the following commands from the project folder:

    python policy_engine.py
    python main.py
    python tests/test_policy.py

## Validation Results

| Test category | Total | Passed | Failed |
|---|---:|---:|---:|
| Original dataset | 24 | 24 | 0 |
| Security tests | 9 | 9 | 0 |
| Total | 33 | 33 | 0 |

Test pass rate: 100% on the evaluated cases.

## Evidence

- results/validation_results.csv
- results/security_tests.csv

## Assumptions

- All input records are synthetic.
- Roles are supplied by the simulated input.
- Tool permissions follow the supplied dataset.
- Unknown requests are denied by default.

## Limitations

- This is a local simulation.
- No real customer accounts are accessed.
- No external API or LLM is connected.
- User identity is not independently authenticated.
- Human approval execution is not implemented.
- The engine evaluates permissions but does not
  execute real tools.
- Passing these tests does not guarantee complete
  security against all possible inputs.

## Conclusion

The project demonstrates bounded tool permissions,
approval boundaries, and rule-based security checks.
All 33 evaluated cases passed successfully.

## Dataset Availability

The original SWYNEX training materials are not
included in this public repository.

To reproduce the original dataset validation,
place the supplied practice-data.csv file inside
the data/ directory.

The additional security tests can be executed
independently without the original dataset:

    python tests/test_policy.py

