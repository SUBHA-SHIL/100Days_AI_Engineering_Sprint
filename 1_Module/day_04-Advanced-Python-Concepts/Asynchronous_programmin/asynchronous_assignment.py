import asyncio
import time


async def greet():
    print("Starting...")
    await asyncio.sleep(2)
    print("Hello from asynchronous Python!")
asyncio.run(greet())

async def process_task(name):
    print(f"Starting {name}")
    await asyncio.sleep(2)
    print(f"Completed {name}")

async def main():
    start = time.perf_counter()
    await process_task("Task A")
    await process_task("Task B")
    await process_task("Task C")
    elapsed = time.perf_counter() - start
    print(f"Sequential time: {elapsed:.2f} seconds\n")
asyncio.run(main())

async def concurrent_execution():
    start = time.perf_counter()
    await asyncio.gather(
        process_task("Task A"),
        process_task("Task B"),
        process_task("Task C")
    )
    elapsed = time.perf_counter() - start
    print(f"Cocurrent time: {elapsed:.2f} seconds\n")
asyncio.run(concurrent_execution())

async def fetch_user():
    await asyncio.sleep(1)
    return {"id": 1, "name": "Rahul"}

async def fetch_orders():
    await asyncio.sleep(1)
    return ["Laptop", "Mouse", "Keyboard"]

async def main():
    users, orders = await asyncio.gather(
        fetch_user(),
        fetch_orders()
    )
    print("Users: ", users)
    print("Orders: ", orders)
asyncio.run(main())
