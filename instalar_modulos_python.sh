#!/data/data/com.termux/files/usr/bin/bash

# Colores
GREEN="\e[32m"
RED="\e[31m"
CYAN="\e[36m"
YELLOW="\e[33m"
RESET="\e[0m"

echo -e "${CYAN}🔍 Verificando entorno Python en Termux...${RESET}"
pkg install -y python > /dev/null 2>&1

# Verificar pip
if ! command -v pip >/dev/null 2>&1; then
    echo -e "${YELLOW}⚠️ pip no encontrado. Instalando pip...${RESET}"
    python -m ensurepip --upgrade
fi

# Preguntar si quiere entorno virtual
read -p "¿Crear entorno virtual? (s/n): " usar_venv
if [[ "$usar_venv" == "s" ]]; then
    echo -e "${GREEN}📁 Creando entorno virtual ~/myenv...${RESET}"
    pip install virtualenv > /dev/null 2>&1
    virtualenv ~/myenv
    source ~/myenv/bin/activate
    echo -e "${GREEN}✅ Entorno virtual activado.${RESET}"
fi

# Lista de librerías
LIBS=(
    # Redes
    scapy netifaces ifaddr nmap ipaddress socketio

    # Hacking y seguridad
    cryptography pycrypto paramiko mitmproxy dnspython

    # Automatización / ADB
    ppadb adb-shell pure-python-adb pyautogui keyboard

    # Web / interfaz
    flask flask-socketio fastapi uvicorn requests
    beautifulsoup4 selenium websocket-client httpx

    # Análisis / datos
    numpy pandas matplotlib seaborn tabulate rich

    # Utilidades
    tqdm colorama termcolor pyfiglet loguru click schedule

    # Otros
    PyYAML lxml pyperclip
)

echo -e "\n${CYAN}📦 Instalando módulos Python...${RESET}"
LOGFILE="log_modulos_python_$(date +%Y%m%d_%H%M%S).log"

for lib in "${LIBS[@]}"; do
    echo -ne "→ Instalando ${lib}... "
    if pip install "$lib" > /dev/null 2>&1; then
        echo -e "${GREEN}✔️${RESET}"
    else
        echo -e "${RED}❌${RESET}"
    fi
done

# Guardar log final
pip freeze > "$LOGFILE"
echo -e "\n${GREEN}✅ Instalación finalizada.${RESET}"
echo -e "${YELLOW}📁 Log de módulos guardado en: $LOGFILE${RESET}"
