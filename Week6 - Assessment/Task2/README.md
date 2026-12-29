# Week 6 Assessment - Task 2
## Parallel Execution and Error Recovery

### Features
- Async lookup tools using asyncio.
- Parallel execution using asyncio.gather().
- Sequential and parallel performance comparison.
- Random timeout simulation.
- Error returned as tool observation.
- Maximum 2 attempts per tool.
- Automatic retry after timeout.
- Three independent agent runs without crashing.

### Tools
1. get_order(order_id)
2. get_customer(customer_id)
3. check_policy(order_id)

### Performance
Sequential: Approximately 3 seconds.
Parallel: Approximately 1 second.

Parallel execution reduces lookup time by approximately 67%.

### Error Recovery
A randomly selected lookup tool fails once with a simulated timeout.
The error is returned as an observation.
The agent retries once and succeeds.

Maximum attempts: 2.

### Run
python agent.py

### Dependencies
Python 3.13+
Python standard library only.
