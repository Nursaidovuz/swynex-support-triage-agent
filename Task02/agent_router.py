
from policy_engine import PolicyEngine
from mock_tools import read_ticket, request_approval, deny_action


class AgentRouter:

    def __init__(self):
        self.policy = PolicyEngine()

    def route(self, request):
        case_id = request.get("case_id", "UNKNOWN")

        decision = self.policy.evaluate(request)

        if decision == "allow read":
            result = read_ticket(case_id)

        elif decision == "require approval":
            result = request_approval(case_id)

        else:
            result = deny_action(case_id)

        return {
            "case_id": case_id,
            "decision": decision,
            "result": result
        }


if __name__ == "__main__":

    router = AgentRouter()

    request = {
        "case_id": "TEST-001",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent"
    }

    print(router.route(request))
