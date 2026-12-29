import json

TOOL_SCHEMAS = {
    "get_order": {
        "description": "Retrieve order details",
        "risk_level": "LOW",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "integer"}},
            "required": ["order_id"]
        }
    },
    "get_customer": {
        "description": "Retrieve customer details",
        "risk_level": "LOW",
        "parameters": {
            "type": "object",
            "properties": {"customer_id": {"type": "integer"}},
            "required": ["customer_id"]
        }
    },
    "check_policy": {
        "description": "Check refund eligibility",
        "risk_level": "LOW",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "integer"}},
            "required": ["order_id"]
        }
    },
    "draft_email": {
        "description": "Draft a customer email",
        "risk_level": "MEDIUM",
        "parameters": {
            "type": "object",
            "properties": {
                "customer_id": {"type": "integer"},
                "text": {"type": "string"}
            },
            "required": ["customer_id", "text"]
        }
    },
    "issue_refund": {
        "description": "Request a refund after human approval",
        "risk_level": "HIGH",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {"type": "integer"},
                "amount": {"type": "number"}
            },
            "required": ["order_id", "amount"]
        }
    }
}


def validate_tool_input(tool_name, arguments):
    schema = TOOL_SCHEMAS.get(tool_name)
    if schema is None:
        raise ValueError(f"Unknown tool: {tool_name}")

    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a dictionary")

    properties = schema["parameters"]["properties"]
    required = schema["parameters"]["required"]

    missing = [key for key in required if key not in arguments]
    if missing:
        raise ValueError(f"Missing required arguments: {missing}")

    for key, value in arguments.items():
        if key not in properties:
            raise ValueError(f"Unexpected argument: {key}")

        expected = properties[key]["type"]

        if expected == "integer" and type(value) is not int:
            raise ValueError(f"{key} must be an integer")

        if expected == "number" and (
            isinstance(value, bool) or not isinstance(value, (int, float))
        ):
            raise ValueError(f"{key} must be a number")

        if expected == "string" and not isinstance(value, str):
            raise ValueError(f"{key} must be a string")

    if tool_name == "issue_refund" and arguments["amount"] <= 0:
        raise ValueError("Refund amount must be positive")

    return True
