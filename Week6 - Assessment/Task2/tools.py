import asyncio
import random

ORDERS = {
    1042: {
        "order_id": 1042,
        "customer_id": 5,
        "amount": 2499.00,
        "status": "delivered"
    }
}

CUSTOMERS = {
    5: {
        "customer_id": 5,
        "name": "Arun",
        "email": "arun.customer@example.com"
    }
}


class AsyncToolRegistry:
    def __init__(self):
        self.failed_tool = random.choice(
            ["get_order", "get_customer", "check_policy"]
        )
        self.failure_used = False

    async def _simulate_call(self, tool_name):
        await asyncio.sleep(1)

        if tool_name == self.failed_tool and not self.failure_used:
            self.failure_used = True
            raise TimeoutError("timeout")

    async def get_order(self, order_id):
        await self._simulate_call("get_order")
        return ORDERS.get(order_id, {"error": "Order not found"})

    async def get_customer(self, customer_id):
        await self._simulate_call("get_customer")
        return CUSTOMERS.get(customer_id, {"error": "Customer not found"})

    async def check_policy(self, order_id):
        await self._simulate_call("check_policy")
        order = ORDERS.get(order_id)

        if not order:
            return {"eligible": False, "reason": "Order not found"}

        return {
            "eligible": order["status"] == "delivered",
            "reason": "Order meets refund policy"
        }
