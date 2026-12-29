from data import ORDERS, CUSTOMERS
from schemas import TOOL_SCHEMAS, validate_tool_input


class ToolRegistry:

    def __init__(self):
        self.tools = {
            "get_order": self.get_order,
            "get_customer": self.get_customer,
            "check_policy": self.check_policy,
            "draft_email": self.draft_email,
            "issue_refund": self.issue_refund
        }

    def execute(self, tool_name, arguments):
        if tool_name not in self.tools:
            raise ValueError("Unknown tool")

        validate_tool_input(tool_name, arguments)
        return self.tools[tool_name](**arguments)

    def get_order(self, order_id):
        order = ORDERS.get(order_id)

        if not order:
            return {"error": "Order not found"}

        return order

    def get_customer(self, customer_id):
        customer = CUSTOMERS.get(customer_id)

        if not customer:
            return {"error": "Customer not found"}

        return customer

    def check_policy(self, order_id):
        order = ORDERS.get(order_id)

        if not order:
            return {"eligible": False, "reason": "Order not found"}

        if order["status"] != "delivered":
            return {"eligible": False, "reason": "Order not delivered"}

        return {
            "eligible": True,
            "reason": "Order meets refund policy"
        }

    def draft_email(self, customer_id, text):
        customer = CUSTOMERS.get(customer_id)

        if not customer:
            return {"error": "Customer not found"}

        return {
            "status": "DRAFT",
            "customer": customer["name"],
            "email": customer["email"],
            "body": text
        }

    def issue_refund(self, order_id, amount):
        order = ORDERS.get(order_id)

        if not order:
            return {"error": "Order not found"}

        if amount <= 0 or amount != order["amount"]:
            return {"error": "Invalid refund amount"}

        return {
            "status": "PENDING APPROVAL",
            "order_id": order_id,
            "amount": amount,
            "message": "Human approval required. No refund issued."
        }
