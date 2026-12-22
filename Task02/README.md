
# SWYNEX - Agentic AI Development Internship

## Task 02 - Build Agent Workflow

### Project Overview

This project implements a local support triage agent
workflow using Python and simulated tool outputs.

It extends the bounded tools and security policy
developed in Task 01.

### Objectives

- Build a local agent routing workflow.
- Integrate the existing policy engine.
- Route requests to appropriate mock tools.
- Block unauthorized actions.
- Require human approval for sensitive actions.
- Record validation results and execution traces.

### Technologies

- Python 3.12
- CSV
- JSON
- VS Code
- Git and GitHub

No external Python packages or API keys are required.

### Agent Architecture

```mermaid
flowchart TD
    A[Input Request] --> B[Agent Router]
    B --> C[Policy Engine]
    C --> D{Policy Decision}
    D -->|Allow read| E[Read Ticket]
    D -->|Require approval| F[Pending Approval]
    D -->|Deny| G[Blocked]
    E --> H[Agent Response]
    F --> H
    G --> H
    H --> I[Results and Traces]
```

### Project Files

- policy_engine.py: Security policy evaluation.
- tool_contract.json: Tool permissions and constraints.
- mock_tools.py: Simulated tool responses.
- agent_router.py: Decision-based routing.
- agent_workflow.py: Batch workflow execution.
- tests/test_workflow.py: Additional validation tests.
- data/: Supplied practice input and documentation.
- results/: Validation results and execution evidence.

### Input Data

The supplied synthetic dataset contains 24 records
with five fields:

- case_id
- intent
- requested_action
- role
- expected_decision

The expected decision is used only for validation,
not for routing.

### How to Run

Place the supplied practice-data.csv in the data folder.

Run the agent workflow:

    python agent_workflow.py

Run additional validation tests:

    python tests/test_workflow.py

### Evaluation Results

| Evaluation | Total | Passed | Failed |
|---|---:|---:|---:|
| Original dataset | 24 | 24 | 0 |
| Additional validation | 9 | 9 | 0 |
| Total | 33 | 33 | 0 |

Observed test pass rate: 100%.

### Validation Evidence

- results/workflow_results.csv
- results/workflow_trace.json
- results/validation_results.csv
- results/workflow_test_log.txt
- results/validation_test_log.txt

### Security Controls

- Policy checks before tool execution.
- Read-only mock ticket retrieval.
- Approval required for plan changes.
- Account deletion blocked.
- Missing and invalid inputs rejected.
- Unknown actions and roles rejected.

### Assumptions and Limitations

- All inputs and tool outputs are synthetic.
- The workflow uses deterministic rules.
- No live LLM or external API is connected.
- Roles are supplied inputs, not authenticated identities.
- Human approval is simulated as a pending state.
- No real account changes are performed.
- Results apply only to the evaluated test cases.
- Production security is not established by these tests.

### AI Assistance

ChatGPT was used to assist with code development,
technical explanations and documentation.
The implementation was executed and tested locally.

### Project Status

Task 02 implementation and validation completed.
