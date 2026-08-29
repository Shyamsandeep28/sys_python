"""Simple business example comparing synchronous and asynchronous programming.

Scenario:
A bakery receives customer orders. In synchronous processing, each order must be
completed before the next one starts. In asynchronous processing, the bakery can
start one order, then move to another while waiting for a slow step, like
packaging or delivery.
"""

import asyncio
import time


# ------------------- Synchronous version -------------------
def bake_order_sync(order_name, prep_time, packaging_time):
    print(f"Order {order_name}: started")
    time.sleep(prep_time)
    print(f"Order {order_name}: prepared")
    time.sleep(packaging_time)
    print(f"Order {order_name}: packed and ready")


def run_synchronous_business():
    print("\n==== Synchronous Programming ====")
    print("The bakery handles one order at a time.")
    start = time.time()

    bake_order_sync("Cake", 2, 1)
    bake_order_sync("Bread", 2, 1)
    bake_order_sync("Cookies", 2, 1)

    total = time.time() - start
    print(f"Total synchronous time: {total:.2f} seconds")


# ------------------- Asynchronous version -------------------
async def bake_order_async(order_name, prep_time, packaging_time):
    print(f"Order {order_name}: started")
    await asyncio.sleep(prep_time)
    print(f"Order {order_name}: prepared")
    await asyncio.sleep(packaging_time)
    print(f"Order {order_name}: packed and ready")


async def run_asynchronous_business():
    print("\n==== Asynchronous Programming ====")
    print("The bakery can start another order while waiting for a slow step.")
    start = time.time()

    await asyncio.gather(
        bake_order_async("Cake", 2, 1),
        bake_order_async("Bread", 2, 1),
        bake_order_async("Cookies", 2, 1),
    )

    total = time.time() - start
    print(f"Total asynchronous time: {total:.2f} seconds")


# ------------------- Main Program -------------------
def main():
    print("Business Example: Bakery Order Processing")
    print("---------------------------------------")
    print("This shows the difference between synchronous and asynchronous work.")

    run_synchronous_business()
    asyncio.run(run_asynchronous_business())

    print("\nSummary:")
    print("- Synchronous: one order completes before the next starts.")
    print("- Asynchronous: many orders can overlap, so work is completed faster.")


if __name__ == "__main__":
    main()
