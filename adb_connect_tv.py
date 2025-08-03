import os
import subprocess
import socket

IP_TV = "192.168.1.21"
PUERTO = 5555

def puerto_abierto(ip, puerto):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((ip, puerto))
        s.close()
        return True
    except:
        return False

def conectar_adb(ip):
    print(f"📡 Conectando a {ip}:{PUERTO}...")
    resultado = subprocess.getoutput(f"adb connect {ip}")
    print(f"🔌 Resultado: {resultado}")
    if "connected" in resultado or "already connected" in resultado:
        return True
    return False

def main():
    print(f"🔍 Escaneando {IP_TV}:{PUERTO}...")
    if puerto_abierto(IP_TV, PUERTO):
        print("✅ Puerto ADB abierto.")
        if conectar_adb(IP_TV):
            print("✅ Conexión ADB exitosa.")
            # Opcional: instalar APK o ejecutar algo
            # os.system("adb install /ruta/a/tu.apk")
        else:
            print("❌ No se pudo conectar con ADB.")
    else:
        print("❌ Puerto 5555 cerrado. ADB por red no disponible.")

if __name__ == "__main__":
    main()
