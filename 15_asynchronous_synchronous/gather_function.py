import asyncio

async def square(n):
    await asyncio.sleep(4)
    return n*n

async def main():
    print(await asyncio.gather(
        square(5),
        square(4),
        square(6)
    ))
  
asyncio.run(main())
    