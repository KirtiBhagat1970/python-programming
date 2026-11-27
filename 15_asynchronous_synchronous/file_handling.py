import asyncio

async def main():
    def w_file():
        with open("sample.txt","w") as f:
            f.write("welcome")
        
    await asyncio.to_thread(w_file)
    print("File written successfully")
    
    def r_file():
            with open("sample.txt","r") as f:
                return f.read()
    
    content=await asyncio.to_thread(r_file)
    print(content)
    
asyncio.run(main())
     