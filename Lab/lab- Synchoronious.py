"""Simple demonstration of synchronous programming in Python.

In synchronous programming, tasks run one after another. Each task must finish
before the next task begins. This example simulates two tasks that take time to
complete, so the total execution time is the sum of both delays.
"""

import time


def task_one():
    print("Task 1 started...")
    time.sleep(2)
    print("Task 1 finished.")


def task_two():
    print("Task 2 started...")
    time.sleep(3)
    print("Task 2 finished.")


def main():
    start_time = time.time()

    print("Synchronous programming example")
    print("------------------------------")
    print("Each task is executed one after the other in sequence.")

    task_one()
    task_two()

    total_time = time.time() - start_time
    print(f"\nTotal time: {total_time:.2f} seconds")
    print("Because tasks run synchronously, Task 2 waits until Task 1 is complete.")


if __name__ == "__main__":
    main()
