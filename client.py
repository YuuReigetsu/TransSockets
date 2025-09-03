import asyncio
from websockets.asyncio.client import connect

async def hello():
    async with connect("ws://localhost:9589") as websocket:
        await websocket.send("Hello guys")
        message = await websocket.recv()
        print(message)

if __name__ == "__main__":
    asyncio.run(hello())