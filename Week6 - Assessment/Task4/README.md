Week 6 Assessment – Task 4

Router and Multi-Agent Design

Overview

This project demonstrates a router pattern that distributes user requests to three specialist agents and supports parallel execution of independent sub-tasks.

Specialist Agents

1. Refund Agent – Handles refund and return-related requests.
2. Order Status Agent – Handles order tracking and delivery-related requests.
3. General Info Agent – Handles general customer enquiries.

Router Pattern

The router analyses the user's request and selects the appropriate specialist agent based on keywords.

Routing Accuracy

Nine test requests were executed, with three requests for each specialist agent.

Agent| Test Requests| Correct Routes
Refund Agent| 3| 3
Order Status Agent| 3| 3
General Info Agent| 3| 3
Total| 9| 9

Routing Accuracy: 9/9 = 100%

Orchestrator and Sub-Agent Design

1. The orchestrator receives and validates the user's request.
2. The router identifies the appropriate specialist agent.
3. The orchestrator delegates the task to the selected sub-agent.
4. Specialist agents independently perform their assigned tasks.
5. Independent sub-tasks run in parallel when possible, and results are aggregated.
6. This design is worthwhile for complex systems requiring specialization, scalability, and independent task execution.

Parallel Execution

Two independent sub-tasks were executed concurrently:

- Order Information: Retrieved order status.
- Refund Policy: Retrieved applicable refund policy information.

Both results were aggregated into one answer using "asyncio.gather()" and "ThreadPoolExecutor".

Technologies Used

- Python
- asyncio
- concurrent.futures
- ThreadPoolExecutor

How to Run

python main.py

Final Results

- Routing Accuracy: 9/9 (100%)
- Orchestrator Design: Completed
- Parallel Execution: Successful
- Result Aggregation: Successful
- Assessment Result: ALL TESTS PASSED