#!/bin/bash
# ============================================================
# VULCAN-X CTF Tool Setup Script
# Run this in WSL2 (Ubuntu): bash setup.sh
# ============================================================

RED='\033[0;31m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${CYAN}"
echo "  ██╗   ██╗██╗   ██╗██╗      ██████╗ █████╗ ███╗   ██╗"
echo "  ██║   ██║██║   ██║██║     ██╔════╝██╔══██╗████╗  ██║"
echo "  ██║   ██║██║   ██║██║     ██║     ███████║██╔██╗ ██║"
echo "  ╚██╗ ██╔╝██║   ██║██║     ██║     ██╔══██║██║╚██╗██║"
echo "   ╚████╔╝ ╚██████╔╝███████╗╚██████╗██║  ██║██║ ╚████║"
echo "    ╚═══╝   ╚═════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝"
echo -e "${NC}"
echo -e "${YELLOW}[*] VULCAN-X CTF Auto-Setup Starting...${NC}"
echo ""

# Update system
echo -e "${GREEN}[+] Updating system...${NC}"
sudo apt-get update -y && sudo apt-get upgrade -y

# Core tools
echo -e "${GREEN}[+] Installing core tools...${NC}"
sudo apt-get install -y \
    python3 python3-pip python3-venv \
    git wget curl \
    binwalk foremost \
    steghide stegseek \
    exiftool imagemagick \
    strings file hexdump xxd \
    nmap gobuster ffuf \
    john hashcat \
    netcat-openbsd socat \
    gdb ltrace strace \
    zip unzip p7zip-full \
    wireshark-common tshark \
    pngcheck \
    radare2 \
    openssl \
    whois dnsutils

# Python CTF libraries
echo -e "${GREEN}[+] Installing Python CTF libraries...${NC}"
pip3 install --break-system-packages \
    pwntools \
    ciphey \
    requests \
    beautifulsoup4 \
    pycryptodome \
    z3-solver \
    gmpy2 \
    sympy \
    scapy \
    pillow \
    stegano \
    web3 \
    cryptography \
    ecdsa \
    pyshark \
    angr

# Ghidra (optional, heavy)
echo -e "${YELLOW}[?] Install Ghidra (Reverse Engineering)? Heavy ~1GB (y/n)${NC}"
read -r ans
if [[ "$ans" == "y" ]]; then
    echo -e "${GREEN}[+] Installing Java + Ghidra...${NC}"
    sudo apt-get install -y openjdk-17-jdk
    wget -q https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_11.1.2_build/ghidra_11.1.2_PUBLIC_20240709.zip -O /tmp/ghidra.zip
    unzip /tmp/ghidra.zip -d ~/tools/
    echo "Ghidra installed at ~/tools/"
fi

# ROPgadget
echo -e "${GREEN}[+] Installing ROPgadget...${NC}"
pip3 install --break-system-packages ROPgadget

# Volatility3 (Memory Forensics)
echo -e "${GREEN}[+] Installing Volatility3...${NC}"
cd /tmp && git clone --quiet https://github.com/volatilityfoundation/volatility3.git
cd volatility3 && pip3 install --break-system-packages -r requirements.txt
sudo ln -sf /tmp/volatility3/vol.py /usr/local/bin/vol3

# Done!
echo ""
echo -e "${CYAN}============================================${NC}"
echo -e "${GREEN}[✓] VULCAN-X Setup Complete!${NC}"
echo -e "${CYAN}============================================${NC}"
echo ""
echo -e "Run the CTF solver with:"
echo -e "${YELLOW}  python3 vulcan.py${NC}"
echo ""
