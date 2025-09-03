import asyncio
from utilities.utilities import *
from websockets.asyncio.server import serve

async def echo(websocket):
    async for message in websocket:
        await websocket.send(message)


async def main(config_data):
    ip = config_data["ip"]
    port = config_data["port"]
    async with serve(echo, ip, port) as server:
        await server.serve_forever()
    

if __name__ == "__main__":
    config_data = load_config()
    asyncio.run(main(config_data))