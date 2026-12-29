Week 6 Assessment – Task 3

Human-in-the-Loop and Safety Guards

Overview

This project implements a human-in-the-loop agent with safety controls, approval workflows, input/output validation, and rate limiting using FastAPI and SQLite.

Features

1. Tool Risk Classification
   
   - READ: Executes automatically.
   - WRITE: Executes and notifies the user.
   - DELETE: Requires human approval.
   - SEND: Requires human approval.

2. Human Approval Workflow
   
   - Creates pending actions for sensitive operations.
   - Supports approving and rejecting pending actions.
   - Updates action and agent run status after a decision.

3. Input Guard
   
   - Checks for out-of-scope requests.
   - Detects sensitive personal information.

4. Output Guard
   
   - Blocks card-number-like data.
   - Rejects unsupported claims.

5. Prompt Injection Protection
   
   - Ignores malicious instructions embedded in order notes.
   - Uses trusted order data for refund amounts.

6. Rate Limiting
   
   - Allows a maximum of 5 agent runs per user per hour.
   - Returns HTTP 429 when the limit is exceeded.

API Endpoints

Method| Endpoint| Description
POST| "/run"| Start an agent run
GET| "/pending-actions"| View pending actions
POST| "/pending-actions/{action_id}/approve"| Approve an action
POST| "/pending-actions/{action_id}/reject"| Reject an action
GET| "/notifications/{user_id}"| View user notifications
GET| "/health"| Health check

Testing Results

Test| Expected Result| Status
Refund approval| Refund approved| PASS
Refund rejection| Refund not issued| PASS
Email drafting| Draft created and notification sent| PASS
Email sending| Human approval required| PASS
Prompt injection| Malicious instruction ignored| PASS
Card number output| Blocked| PASS
Unsupported claim| Blocked| PASS
Rate limit| 6th run returns HTTP 429| PASS

Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn

Running the Application

python -m uvicorn main:app --reload

Open Swagger documentation:

"http://127.0.0.1:8000/docs"

Note

Refund execution and email sending are simulated for assessment purposes. This project demonstrates approval workflows and safety controls, not real payment or email transactions.