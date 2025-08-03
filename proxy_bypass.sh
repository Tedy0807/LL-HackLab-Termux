#!/data/data/com.termux/files/usr/bin/bash

# proxy_bypass.sh - Detecta y elimina el proxy HTTP global de una TV Box Android vía ADB

echo -e "\n📡 Verificando conexión ADB con la TV Box..."
if adb get-state | grep -q "device"; then
    echo "✅ ADB conectado."

    echo -e "\n🔍 Detectando proxy HTTP global en TV Box..."
    PROXY_ACTUAL=$(adb shell settings get global http_proxy)

    if [[ "$PROXY_ACTUAL" != "null" && -n "$PROXY_ACTUAL" ]]; then
        echo "⚠️ Proxy detectado: $PROXY_ACTUAL"
        echo "🚫 Eliminando proxy HTTP global..."
        adb shell settings put global http_proxy :0
        echo "✅ Proxy desactivado correctamente."
    else
        echo "✅ No hay proxy configurado en la TV Box."
    fi
else
    echo "❌ ADB no está conectado. Ejecuta primero: adb connect 192.168.1.21:5555"
fi
