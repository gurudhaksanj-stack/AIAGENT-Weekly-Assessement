import asyncio
from concurrent.futures import ThreadPoolExecutor


# -------------------------------
# Specialist Agents
# -------------------------------

def refund_agent(request: str) -> str:
    return f"Refund Agent: Handling refund-related request: {request}"


def order_status_agent(request: str) -> str:
    return f"Order Status Agent: Checking order information: {request}"


def general_info_agent(request: str) -> str:
    return f"General Info Agent: Handling general query: {request}"


# -------------------------------
# Router
# -------------------------------

def router(request: str) -> str:
    text = request.lower()

    refund_keywords = [
        "refund",
        "return",
        "money back",
        "reimbursement"
    ]

    order_keywords = [
        "order status",
        "track order",
        "delivery",
        "shipment",
        "where is my order"
    ]

    if any(keyword in text for keyword in refund_keywords):
        return "refund"

    if any(keyword in text for keyword in order_keywords):
        return "order-status"

    return "general-info"


# -------------------------------
# Route to Specialist
# -------------------------------

def route_request(request: str) -> dict:
    agent_type = router(request)

    agents = {
        "refund": refund_agent,
        "order-status": order_status_agent,
        "general-info": general_info_agent
    }

    result = agents[agent_type](request)

    return {
        "request": request,
        "selected_agent": agent_type,
        "result": result
    }


# -------------------------------
# Routing Accuracy Test
# -------------------------------

TEST_REQUESTS = [
    ("I want a refund for my order", "refund"),
    ("Please return my money back", "refund"),
    ("I need reimbursement for my purchase", "refund"),

    ("What is my order status?", "order-status"),
    ("Track order 1042", "order-status"),
    ("Where is my order delivery?", "order-status"),

    ("What are your business hours?", "general-info"),
    ("Tell me about your company", "general-info"),
    ("How can I contact customer support?", "general-info")
]


def test_routing():
    correct = 0

    print("\n========== ROUTING TEST RESULTS ==========")

    for request, expected in TEST_REQUESTS:
        actual = router(request)
        passed = actual == expected

        if passed:
            correct += 1

        print(f"\nRequest: {request}")
        print(f"Expected: {expected}")
        print(f"Actual: {actual}")
        print(f"Result: {'PASS' if passed else 'FAIL'}")

    total = len(TEST_REQUESTS)
    accuracy = (correct / total) * 100

    print("\n========== ACCURACY SUMMARY ==========")
    print(f"Total Requests: {total}")
    print(f"Correct Routes: {correct}")
    print(f"Routing Accuracy: {accuracy:.0f}%")

    return correct, total, accuracy


# -------------------------------
# Parallel Sub-Agents
# -------------------------------

def check_order_information():
    return {
        "task": "Order Information",
        "result": "Order 1042 status: Delivered"
    }


def check_refund_policy():
    return {
        "task": "Refund Policy",
        "result": "Refund requests are subject to the applicable return policy."
    }


async def run_parallel_tasks():
    loop = asyncio.get_running_loop()

    with ThreadPoolExecutor(max_workers=2) as executor:
        results = await asyncio.gather(
            loop.run_in_executor(executor, check_order_information),
            loop.run_in_executor(executor, check_refund_policy)
        )

    print("\n========== PARALLEL TASK AGGREGATION ==========")

    aggregated_answer = {
        "order_information": results[0],
        "refund_policy": results[1]
    }

    print("Aggregated Answer:")
    for key, value in aggregated_answer.items():
        print(f"{key}: {value}")

    return aggregated_answer


# -------------------------------
# Orchestrator Design
# -------------------------------

ORCHESTRATOR_DESIGN = [
    "1. The orchestrator receives and validates the user's request.",
    "2. The router identifies the appropriate specialist agent.",
    "3. The orchestrator delegates the task to the selected sub-agent.",
    "4. Specialist agents independently perform their assigned tasks.",
    "5. Independent sub-tasks run in parallel when possible, and results are aggregated.",
    "6. This design is worthwhile for complex systems requiring specialization, scalability, and independent task execution."
]


# -------------------------------
# Main Execution
# -------------------------------

async def main():
    correct, total, accuracy = test_routing()

    print("\n========== ORCHESTRATOR DESIGN ==========")
    for line in ORCHESTRATOR_DESIGN:
        print(line)

    await run_parallel_tasks()

    print("\n========== FINAL SUMMARY ==========")
    print(f"Routing Accuracy: {correct}/{total} ({accuracy:.0f}%)")
    print("Parallel Execution: SUCCESS")

    if correct == total:
        print("Assessment Result: ALL TESTS PASSED")
    else:
        print("Assessment Result: SOME TESTS FAILED")


if __name__ == "__main__":
    asyncio.run(main())