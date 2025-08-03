import socket
import subprocess

def puerto_abierto(ip, puerto):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect((ip, puerto))
        s.close()
        return True
    except:
        return False

def scan_puertos(ip, inicio, fin):
    abiertos = []
    print(f"Escaneando puertos {inicio}-{fin} en {ip}...")
    for p in range(inicio, fin+1):
        if puerto_abierto(ip, p):
            print(f"Puerto abierto: {p}")
            abiertos.append(p)
    if not abiertos:
        print("No se detectaron puertos abiertos.")
    return abiertos

def conectar_adb(ip, puerto):
    print(f"Conectando ADB a {ip}:{puerto} ...")
    resultado = subprocess.getoutput(f"adb connect {ip}:{puerto}")
    print(f"Resultado: {resultado}")
    return "connected" in resultado or "already connected" in resultado

def main():
    ip = input("Ingresa la IP de la TV Box: ").strip()
    inicio = 5500
    fin = 5700

    abiertos = scan_puertos(ip, inicio, fin)
    if not abiertos:
        return

    print("\nPuertos abiertos detectados:")
    for i, p in enumerate(abiertos):
        print(f"[{i}] {p}")

    try:
        opcion = int(input(f"Elige puerto para conectar (0-{len(abiertos)-1}): "))
        puerto = abiertos[opcion]
    except (ValueError, IndexError):
        print("Opción inválida.")
        return

    if conectar_adb(ip, puerto):
        print("Conexión ADB exitosa.")
    else:
        print("Error al conectar con ADB.")

if __name__ == "__main__":
    main()
