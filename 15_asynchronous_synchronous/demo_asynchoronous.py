import asyncio

async def demo():
    for i in range(4):
        print("Task started")
        await asyncio.sleep(2)
        print("Task completed")
    
asyncio.run(demo())
    
  