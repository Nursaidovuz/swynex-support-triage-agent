
from policy_engine import PolicyEngine
from mock_tools import read_ticket, request_approval, deny_action


class AgentRouter:

    def __init__(self):
        self.policy = PolicyEngine()

    def route(self, request):

        case_id = "UNKNOWN"

        if isinstance(request, dict):
            value = request.get("case_id")

            if isinstance(value, str) and value.strip():
                case_id = value

        decision = self.policy.evaluate(request)
        selected_tool = None

        try:
            if decision == "allow read":
                selected_tool = "read_ticket"
                result = read_ticket(case_id)

            elif decision == "require approval":
                selected_tool = "request_approval"
                result = request_approval(case_id)

            else:
                result = deny_action(case_id)

        except TimeoutError:
            result = {
                "case_id": case_id,
                "tool": selected_tool,
                "status": "timeout",
                "message": "Tool execution timed out.",
                "simulated": True
            }

        except Exception:
            result = {
                "case_id": case_id,
                "tool": selected_tool,
                "status": "tool_error",
                "message": "Tool execution failed.",
                "simulated": True
            }

        return {
            "case_id": case_id,
            "decision": decision,
            "result": result
        }
