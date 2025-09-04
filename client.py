import asyncio
from utilities.utilities import *
from websockets.asyncio.client import connect
import pyaudio
import json
import sys
import os

#Captura o microfone e manda dados para o servidor
async def captureSend(websocket, stream):
    while True:
        #text = stream.read(1024, False)
        text = await asyncio.to_thread(stream.read, 1024, False)
        await websocket.send(text)

#Recebe dados e printa na tela
async def recievePrint(websocket):
    message = ""
    while True:
        try:
            print("to aqui")
            new_message = await asyncio.wait_for(websocket.recv(), timeout=5)
            if new_message.endswith("break"):
                message += new_message[:-5]
                print(message)
                message = ""
            else:
                message += new_message
            print(message)
        except Exception as e:
            print(f"WebSocket error: {e}")
            



async def main(config_data):
    ip = config_data["ip"]
    port = config_data["port"]
    cap = pyaudio.PyAudio()

    for i in range(cap.get_device_count()):
        info = cap.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            print(f"Device {i}: {info['name']} (Input Channels: {info['maxInputChannels']})")

    DEVICE_INDEX = 11

    stream = cap.open(format=pyaudio.paInt16,channels=1,rate=16000,frames_per_buffer=8192, input=True, input_device_index=DEVICE_INDEX)
    stream.start_stream()

    async with connect(f"ws://{ip}:{port}") as websocket:
        send_task = asyncio.create_task(captureSend(websocket, stream))
        recieve_task = asyncio.create_task(recievePrint(websocket))

        await asyncio.gather(send_task, recieve_task)
if __name__ == "__main__":


    config_data = load_config()
    asyncio.run(main(config_data))