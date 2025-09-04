import asyncio
from utilities.utilities import *
from websockets.asyncio.server import serve
from vosk import Model , KaldiRecognizer
from json import loads

model = Model(r"./utilities/vosk-model-small-pt-0.3")
recognizer = KaldiRecognizer(model,16000)


async def echo(websocket):
    """
    async for message in websocket:
        print(message)
        #text = input()
        if recognizer.AcceptWaveform(message):
            await websocket.send(recognizer.Result())"""   
    full_chunk = b""
    posicao_cursor = 0   
    while True:
        data = await websocket.recv()  # receives bytes
        
        if isinstance(data, bytes):
            print(f"Received {len(data)} bytes")  # just print length
            #print(data)
            full_chunk += data
            print(len(full_chunk))
            if len(full_chunk) >= 4096:
                chunk = full_chunk[:4096]
                full_chunk = full_chunk[4096:]
                if recognizer.AcceptWaveform(chunk):
                    result = recognizer.Result()
                    result = loads(result)["text"]
                    novas_palavras = result[posicao_cursor:] +" break"
                    posicao_cursor = 0
                else:
                    result = recognizer.PartialResult()
                    print(result)
                    result = loads(result)["partial"]
                    novas_palavras = result[posicao_cursor:]
                    posicao_cursor = len(result)
                
                print(novas_palavras)
                if novas_palavras == "":
                    pass
                else:
                    await websocket.send(novas_palavras)

        else:
            print("Received non-binary data:", data)


async def main(config_data):
    ip = config_data["ip"]
    port = config_data["port"]
    async with serve(echo, ip, port) as server:
        await server.serve_forever()
    

if __name__ == "__main__":
    config_data = load_config()
    asyncio.run(main(config_data))
    
