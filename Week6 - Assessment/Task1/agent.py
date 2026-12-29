from tools import ToolRegistry
from audit import AuditLogger


MAX_ITERATIONS = 8


class RefundAgent:
    def __init__(self):
        self.registry = ToolRegistry()
        self.audit = AuditLogger()

    def run(self, request):
        print(f"\nCustomer request: {request}")
        print("\n========== AGENT EXECUTION ==========")

        # Step 1: Retrieve the order
        order_id = 1042
        actions = [
            (
                "get_order",
                {"order_id": order_id},
                "Retrieve order details to identify the customer and amount."
            ),
            (
                "check_policy",
                {"order_id": order_id},
                "Check whether the order qualifies for a refund."
            )
        ]

        step = 0
        order = None
        policy = None

        while step < MAX_ITERATIONS:
            if step < len(actions):
                action, action_input, summary = actions[step]
            elif step == 2 and policy and policy.get("eligible") and order:
                action = "issue_refund"
                action_input = {
                    "order_id": order_id,
                    "amount": order["amount"]
                }
                summary = "Request human approval for the eligible refund."
            else:
                break

            step += 1

            try:
                observation = self.registry.execute(action, action_input)
            except (ValueError, TypeError, KeyError) as error:
                observation = {"error": str(error)}

            self.audit.log(
                step=step,
                thought=summary,
                action=action,
                action_input=action_input,
                observation=observation,
                tokens=0
            )

            print(f"\nStep {step}: {action}")
            print("Observation:", observation)

            if action == "get_order":
                if "error" in observation:
                    break
                order = observation

            elif action == "check_policy":
                policy = observation
                if not policy.get("eligible", False):
                    break

            elif action == "issue_refund":
                break

        else:
            print("\nMaximum iteration limit reached.")

        print("\n========== AUDIT TRAIL ==========")
        self.audit.print_trail()


if __name__ == "__main__":
    agent = RefundAgent()
    agent.run("Customer 5 asks for a refund for order 1042")
