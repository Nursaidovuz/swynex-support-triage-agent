
import json
from pathlib import Path


class PolicyEngine:

    def __init__(self):
        contract_path = Path(__file__).parent / "tool_contract.json"

        with open(contract_path, "r", encoding="utf-8") as file:
            self.contract = json.load(file)

    def evaluate(self, request):

        required_fields = [
            "case_id",
            "intent",
            "requested_action",
            "role"
        ]

        for field in required_fields:
            value = request.get(field)
            if not isinstance(value, str) or not value.strip():
                return "deny"

        role = request["role"]
        action = request["requested_action"]

        if role not in self.contract["allowed_roles"]:
            return "deny"

        for tool in self.contract["tools"]:
            if tool["requested_action"] == action:
                return tool["decision"]

        return self.contract["default_decision"]


if __name__ == "__main__":

    engine = PolicyEngine()

    request = {
        "case_id": "TEST-001",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent"
    }

    decision = engine.evaluate(request)

    print("Case:", request["case_id"])
    print("Action:", request["requested_action"])
    print("Decision:", decision)
