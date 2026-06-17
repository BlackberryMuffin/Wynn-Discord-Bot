import asyncio

async def task_1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task_2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 completed")

async def main():
    await asyncio.gather(task_1(), task_2(), task_2(), task_2(), task_2(), task_2())

asyncio.run(main())
