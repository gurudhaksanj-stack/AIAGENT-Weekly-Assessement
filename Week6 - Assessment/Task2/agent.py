import asyncio
import time

from tools import AsyncToolRegistry

MAX_RETRIES = 2


async def lookup_with_retry(tool_name, function, **kwargs):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            result = await function(**kwargs)

            if attempt > 1:
                print(f"Retry {attempt - 1} succeeded")

            return {
                "tool": tool_name,
                "status": "success",
                "observation": result,
                "attempts": attempt
            }

        except TimeoutError as error:
            observation = {"error": str(error)}
            print(f"Tool failed: {observation['error']} -> retry {attempt}")

            if attempt == MAX_RETRIES:
                return {
                    "tool": tool_name,
                    "status": "failed",
                    "observation": observation,
                    "attempts": attempt
                }

    return {"tool": tool_name, "status": "failed"}


async def sequential_lookup(registry):
    start = time.perf_counter()

    results = [
        await lookup_with_retry(
            "get_order", registry.get_order, order_id=1042
        ),
        await lookup_with_retry(
            "get_customer", registry.get_customer, customer_id=5
        ),
        await lookup_with_retry(
            "check_policy", registry.check_policy, order_id=1042
        )
    ]

    return time.perf_counter() - start, results


async def parallel_lookup(registry):
    start = time.perf_counter()

    results = await asyncio.gather(
        lookup_with_retry(
            "get_order", registry.get_order, order_id=1042
        ),
        lookup_with_retry(
            "get_customer", registry.get_customer, customer_id=5
        ),
        lookup_with_retry(
            "check_policy", registry.check_policy, order_id=1042
        )
    )

    return time.perf_counter() - start, results


async def run_agent(run_number):
    print(f"\n========== AGENT RUN {run_number} ==========")

    registry = AsyncToolRegistry()

    try:
        elapsed, observations = await parallel_lookup(registry)

        for item in observations:
            print(item)

        status = (
            "SUCCESS"
            if all(item["status"] == "success" for item in observations)
            else "PARTIAL"
        )

        print(f"Run status: {status}")
        print(f"Execution time: {elapsed:.2f} seconds")

    except Exception as error:
        print(f"Agent recovered from unexpected error: {error}")


async def main():
    print("========== PERFORMANCE COMPARISON ==========")

    benchmark_registry = AsyncToolRegistry()
    benchmark_registry.failed_tool = None

    sequential_time, _ = await sequential_lookup(benchmark_registry)

    parallel_registry = AsyncToolRegistry()
    parallel_registry.failed_tool = None

    parallel_time, _ = await parallel_lookup(parallel_registry)

    print(
        f"Sequential {sequential_time:.2f} s | "
        f"Parallel {parallel_time:.2f} s"
    )

    print("\n========== THREE ERROR-RECOVERY RUNS ==========")

    for number in range(1, 4):
        await run_agent(number)

    print("\nAll 3 agent runs completed without crashing.")


if __name__ == "__main__":
    asyncio.run(main())
