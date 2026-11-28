import asyncio

async def task1(name):
    print(f"{name} started")
    await asyncio.sleep(2)
    print(f"{name} completed")
    
async def task2(name):
    print(f"{name} started")
    await asyncio.sleep(3)
    print(f"{name} completed")
    
async def task3(name):
    print(f"{name} started")
    await asyncio.sleep(1)
    print(f"{name} completed")
    
async def main():
    print(await asyncio.gather(
        task1("task1"),
        task2("task2"),
        task3("task3")
    ))

    print("Main ended")

asyncio.run(main())
    