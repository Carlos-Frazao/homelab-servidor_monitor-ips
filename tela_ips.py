import serial
import psutil
import socket
from PIL import Image, ImageDraw
import time

PORTA = '/dev/ttyACM0'

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except: return "127.0.0.1"

def converter_para_rgb565(img):
    pixels = img.getdata()
    buffer = bytearray()
    for r, g, b in pixels:
        rgb = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
        buffer.append(rgb & 0xFF)
        buffer.append((rgb >> 8) & 0xFF)
    return bytes(buffer)

try:
    ser = serial.Serial(PORTA, 115200, timeout=1)
    while True:
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        # Captura a temperatura (pode variar o nome dependendo do driver)
        temp = psutil.sensors_temperatures().get('coretemp', [None])[0].current if psutil.sensors_temperatures().get('coretemp') else 0
        
        img = Image.new('RGB', (320, 480), color=(5, 5, 20))
        draw = ImageDraw.Draw(img)
        
        # Design Centralizado
        draw.text((80, 20), "MONITOR GAMER", fill=(0, 255, 255))
        draw.line((20, 45, 300, 45), fill=(100, 100, 100))

        # CPU e Temperatura
        draw.text((40, 80), f"CPU: {cpu}%", fill=(255, 255, 255))
        draw.text((200, 80), f"{temp}C", fill=(255, 100, 0)) # Estilo Gamer
        draw.rectangle([40, 105, 280, 125], outline=(255, 255, 255), width=2)
        draw.rectangle([42, 107, 42 + (cpu * 2.36), 123], fill=(0, 255, 0))
        
        # RAM
        draw.text((40, 180), f"RAM: {ram}%", fill=(255, 255, 255))
        draw.rectangle([40, 205, 280, 225], outline=(255, 255, 255), width=2)
        draw.rectangle([42, 207, 42 + (ram * 2.36), 223], fill=(0, 200, 255))

        # Rede e IP (Fundo destacado)
        draw.rectangle([20, 300, 300, 360], fill=(20, 20, 50))
        draw.text((40, 310), "IP LOCAL:", fill=(255, 255, 0))
        draw.text((40, 335), f"{get_ip()}", fill=(255, 255, 255))
        
        draw.text((100, 450), "UFMT CC/ADS", fill=(80, 80, 80))

        ser.write(b'\xef\xef\x12\x00\x00\x00')
        ser.write(converter_para_rgb565(img))
        time.sleep(1)
except Exception as e: print(f"Erro: {e}")
