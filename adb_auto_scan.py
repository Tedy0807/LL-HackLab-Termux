#!/usr/bin/env python3
import os
import subprocess
import time

ip_tv = "192.168.1.21"
apk_path = os.path.expanduser("~/downloads/RemoteControlTV.apk")

def barra(texto):
    print(f"{texto}", end="", flush=True)
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print(" ✅")

def ejecutar_comando(cmd):
    try:
        return subprocess.check_output(cmd, shell=True).decode()
    except:
        return None

print(f"📡 Conectando a {ip_tv}:5555")
barra("Intentando conexión ADB")
conectar = ejecutar_comando(f"adb connect {ip_tv}:5555")
print(conectar)

if "connected" in conectar or "already connected" in conectar:
    barra("Instalando APK")
    resultado = ejecutar_comando(f"adb install -r {apk_path}")
    print(resultado)

    barra("Lanzando aplicación")
    ejecutar_comando("adb shell monkey -p com.android.tv.settings 1")  # Reemplaza por paquete real si cambia
else:
    print("❌ No se pudo conectar al dispositivo ADB.")
