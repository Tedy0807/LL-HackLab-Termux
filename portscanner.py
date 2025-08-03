#!/usr/bin/env python3
import socket
import time

ip = "192.168.1.21"
puertos = range(1, 65535)

print(f"🔍 Escaneando puertos abiertos en {ip}")
inicio = time.time()
for puerto in puertos:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)
        resultado = sock.connect_ex((ip, puerto))
        if resultado == 0:
            print(f"[{time.strftime('%H:%M:%S')}] PUERTO ABIERTO: {puerto}")
        sock.close()
    except:
        pass
fin = time.time()
print(f"✅ Escaneo completado en {round(fin - inicio, 2)} segundos.")
