import asyncio
from utilities.utilities import *
from websockets.asyncio.client import connect

async def hello(config_data):
    ip = config_data["ip"]
    port = config_data["port"]
    async with connect(f"ws://{ip}:{port}") as websocket:
        await websocket.send("Hello guys")
        message = await websocket.recv()
        print(message)

if __name__ == "__main__":
    config_data = load_config()
    asyncio.run(hello(config_data))