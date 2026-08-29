import asyncio
import time
start = time.time()
async def fetch_data(name, delay):
    print(f"Fetching {name}...")
    await asyncio.sleep(delay)
    print(f"{name} done!")

async def main():
 await asyncio.gather(
fetch_data("User Data", 5),
fetch_data("Orders", 1),
fetch_data("Products", 3)
 )
 asyncio.run(main)

end_time=time.time()
print("total time:", end_time-start)