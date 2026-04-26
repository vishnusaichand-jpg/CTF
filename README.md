# VULCAN-X CTF Auto-Solver 🚩

> **All-in-one automated CTF toolkit covering all 9 CYBERWAR categories**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![CTF](https://img.shields.io/badge/CTF-Ready-red)

## 📋 Categories Covered

| # | Category | Tools Used |
|---|---|---|
| 1 | 🔐 Cryptography | Ciphey, Base64, Hex, ROT13/47, Morse, Caesar |
| 2 | 🔍 Digital Forensics | binwalk, foremost, exiftool, strings |
| 3 | 🖼️ Steganography | steghide, stegseek, zsteg, pngcheck |
| 4 | 🌐 Web Security | requests, gobuster, HTML parser |
| 5 | 💻 Binary / RE | strings, checksec, readelf, radare2 |
| 6 | 🔑 Hash Cracking | john, hashcat, auto-identify |
| 7 | 📡 Network / PCAP | tshark, wireshark |
| 8 | ⛓️ Blockchain | web3.py templates |
| 9 | 🛡️ System Hardening | SUID, sudo, capabilities, linpeas |

---

## 🚀 Quick Start (WSL2 / Linux)

### Step 1: Install all tools
```bash
git clone https://github.com/YOUR_USERNAME/VULCAN-X.git
cd VULCAN-X
bash setup.sh
```

### Step 2: Run the solver
```bash
python3 vulcan.py
```

---

## 💡 Usage

```
  SELECT MODULE:
  [1] Cryptography (Auto-decode ciphers)
  [2] Forensics (File analysis)
  [3] Steganography (Hidden in images)
  [4] Web Security (URL/HTML scan)
  [5] Binary / Reverse Engineering
  [6] Hash Cracker (john/hashcat)
  [7] Network / PCAP Analysis
  [8] Blockchain Security
  [9] System Hardening / PrivEsc
  [0] Exit
```

---

## 📁 Project Structure

```
VULCAN-X/
├── vulcan.py        # Main CTF solver (all 9 modules)
├── setup.sh         # Auto-installer for all tools
├── backend/
│   ├── main.py      # FastAPI backend (optional)
│   └── requirements.txt
├── frontend/        # Web dashboard (optional)
└── README.md
```

---

## ⚡ Features

- 🚩 **Auto Flag Detection** — regex scans for `flag{}`, `CTF{}`, `CYBERWAR{}` patterns
- 🔐 **50+ Cipher Support** via Ciphey integration
- 📁 **Any File Type** — images, binaries, pcap, zip, text
- 🌐 **Web Recon** — auto checks 30+ common CTF paths
- 🎯 **One Command** — single script, no complex setup

---

## 🛠️ Requirements

- Python 3.8+
- WSL2 (Ubuntu recommended) or Kali Linux
- Run `bash setup.sh` to install everything

---

*Built for CYBERWAR CTF Competition 🏆*
