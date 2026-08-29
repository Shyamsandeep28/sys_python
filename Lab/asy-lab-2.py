import asyncio
import time
start = time.time()
async def greet(name, delay):
    print(f"{name}: started")
    print(f"Hello, {name}! Waiting {delay} seconds...")
    await asyncio.sleep(delay)   # Non-blocking wait
    print(f"Good to see you, {name}!")
    print(f"{name}: fineshed")


async def main():
    await asyncio.gather(
        greet("Alice", 2),
        greet("Bob", 1),
        greet("Carol", 2)
    )

asyncio.run(main())
end_time=time.time()
print("total time:", end_time-start)