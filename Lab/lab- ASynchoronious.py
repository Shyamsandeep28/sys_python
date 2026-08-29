"""Simple demonstration of asynchronous programming in Python.

Asynchronous programming allows multiple tasks to start without waiting for each
other to finish. This example uses asyncio to simulate tasks that run while the
main program continues.
"""

import asyncio
import time


async def task_one():
    print("Task 1 started...")
    await asyncio.sleep(2)
    print("Task 1 finished.")


async def task_two():
    print("Task 2 started...")
    await asyncio.sleep(3)
    print("Task 2 finished.")


async def main():
    start_time = time.time()

    print("Asynchronous programming example")
    print("--------------------------------")
    print("Tasks can run independently without waiting for each other.")

    await asyncio.gather(task_one(), task_two())

    total_time = time.time() - start_time
    print(f"\nTotal time: {total_time:.2f} seconds")
    print("Because tasks run asynchronously, both tasks overlap in time.")


if __name__ == "__main__":
    asyncio.run(main())
