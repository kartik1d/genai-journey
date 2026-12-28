"""Compare calling slow APIs one by one with calling them together."""

import asyncio
import time


async def fake_api(name: str, seconds: int) -> str:
    print(f"{name}: start")
    await asyncio.sleep(seconds)
    print(f"{name}: done")
    return f"{name} done"


async def one_by_one() -> None:
    print("--- one by one ---")
    start = time.perf_counter()
    users = await fake_api("users", 1)
    orders = await fake_api("orders", 2)
    payments = await fake_api("payments", 3)
    print([users, orders, payments])
    print(f"took {time.perf_counter() - start:.1f}s")


async def together() -> None:
    print("--- together ---")
    start = time.perf_counter()
    results = await asyncio.gather(
        fake_api("payments", 3),
        fake_api("users", 1),
        fake_api("orders", 2),
    )
    print(results)
    print(f"took {time.perf_counter() - start:.1f}s")


async def with_timeout() -> None:
    print("--- with timeout ---")
    try:
        # payments needs 3s, so a 2s limit cancels it. With 5s it would finish.
        result = await asyncio.wait_for(fake_api("payments", 3), timeout=2)
        print(result)
    except TimeoutError:
        print("payments: too slow, skipped")


async def main() -> None:
    await one_by_one()
    await together()
    await with_timeout()


if __name__ == "__main__":
    asyncio.run(main())
