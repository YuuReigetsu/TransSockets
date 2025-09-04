import os
import sys
import pyaudio

# Suprimir mensagens de erro do ALSA
sys.stderr = open(os.devnull, "w")

# Inicializa PyAudio
p = pyaudio.PyAudio()

# Lista dispositivos de entrada disponíveis
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f"Device {i}: {info['name']} (Input Channels: {info['maxInputChannels']})")

# Escolha o índice do dispositivo de microfone
DEVICE_INDEX = 11  # substitua pelo índice correto do seu microfone listado acima

# Abre o stream do microfone
stream = p.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=16000,
    input=True,
    input_device_index=DEVICE_INDEX,
    frames_per_buffer=4096
)

print("Gravando áudio... Pressione Ctrl+C para parar.")

try:
    while True:
        data = stream.read(4096, exception_on_overflow=False)
        print(f"Lidos {len(data)} bytes de áudio")
except KeyboardInterrupt:
    print("Parando gravação...")

stream.stop_stream()
stream.close()
p.terminate()
