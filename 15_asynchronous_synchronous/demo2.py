import asyncio

async def main():
    print("One")
    await asyncio.sleep(1)
    await fun()
    print("four")
    await asyncio.sleep(1)
    print("five")
    await asyncio.sleep(1)
    
async def fun():
    await asyncio.sleep(1)
    print("two")
    await asyncio.sleep(1)
    print("three")
    
asyncio.run(main())
    
    
    
    