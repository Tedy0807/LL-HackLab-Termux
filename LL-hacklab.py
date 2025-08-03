#!/usr/bin/env python3
import os
import time
import subprocess

def barra_progreso(etapa, duracion=2):
    print(f"[{etapa}] ", end="", flush=True)
    for _ in range(3):
        time.sleep(duracion / 3)
        print(".", end="", flush=True)
    print(" ✅")

def verificar_archivo(path):
    return os.path.exists(path)

def menu():
    while True:
        os.system("clear")
        print("🧪 MENÚ DIAGNÓSTICO LL-HackLab")
        print("1. Escanear puertos (portscanner)")
        print("2. Escanear y conectar ADB (adb_auto_scan)")
        print("3. Lanzar entorno (hacklab)")
        print("4. Salir")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            archivo = os.path.expanduser("~/scripts/portscanner.py")
            if verificar_archivo(archivo):
                barra_progreso("Escaneando puertos")
                os.system(f"python3 {archivo}")
            else:
                print("❌ Script portscanner.py no encontrado.")
        elif opcion == "2":
            archivo = os.path.expanduser("~/scripts/adb_auto_scan.py")
            if verificar_archivo(archivo):
                barra_progreso("Ejecutando ADB Auto Scan")
                os.system(f"python3 {archivo}")
            else:
                print("❌ Script adb_auto_scan.py no encontrado.")
        elif opcion == "3":
            print("🚀 Lanzamiento de entorno (en construcción)")
        elif opcion == "4":
            break
        else:
            print("❌ Opción inválida.")
        input("\nPresiona Enter para continuar...")

menu()
