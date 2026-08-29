import asyncio
async def work(name , delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} fineshed")
async def main():
    task1= asyncio.create_task(work("A",3))
    task2= asyncio.create_task(work("B",2))
    task3= asyncio.create_task(work("C",1))

    await task1
    await task2
    await task3
asyncio.run(main())

