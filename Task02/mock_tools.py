
def read_ticket(case_id):
    return {
        "case_id": case_id,
        "tool": "read_ticket",
        "status": "success",
        "message": "Synthetic ticket retrieved.",
        "simulated": True
    }


def request_approval(case_id):
    return {
        "case_id": case_id,
        "tool": "request_approval",
        "status": "pending_approval",
        "message": "Human approval is required.",
        "simulated": True
    }


def deny_action(case_id):
    return {
        "case_id": case_id,
        "tool": None,
        "status": "blocked",
        "message": "Action denied by security policy.",
        "simulated": True
    }


if __name__ == "__main__":
    print(read_ticket("TEST-001"))
    print(request_approval("TEST-002"))
    print(deny_action("TEST-003"))
