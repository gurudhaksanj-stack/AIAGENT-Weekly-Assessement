Week 6 - Assessment

Task 1: Agent Core and Audit Trail

Overview

A rule-based customer refund agent that researches orders, checks refund eligibility, and requests human approval before any refund action.

Tools

1. get_order(order_id) - LOW
2. get_customer(customer_id) - LOW
3. check_policy(order_id) - LOW
4. draft_email(customer_id, text) - MEDIUM
5. issue_refund(order_id, amount) - HIGH

Agent Loop

- Maximum 8 iterations.
- Stops on final answer, terminal tool result, or iteration limit.
- Tool arguments are validated against schemas.

Audit Logging

Each step is recorded in JSONL format with:

- run_id
- timestamp
- step
- thought (brief decision summary)
- action
- action_input
- observation
- tokens

Customer email addresses are masked in audit records.

Human Approval

Refund execution is not performed automatically.
The issue_refund tool returns PENDING APPROVAL.

Run

python agent.py

Dependencies

Python standard library only.