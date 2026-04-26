#!/usr/bin/env python3
"""
VULCAN-X CTF Auto-Solver
Covers: Binary, Web, Crypto, RE, Blockchain, Forensics, Cloud, Malware, System Hardening
Usage: python3 vulcan.py
"""

import os, sys, re, base64, binascii, subprocess, hashlib, struct, string
from pathlib import Path

try:
    import requests
    from bs4 import BeautifulSoup
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

# ─── COLORS ───────────────────────────────────────────────
R='\033[91m'; G='\033[92m'; Y='\033[93m'; C='\033[96m'; W='\033[0m'; B='\033[94m'

BANNER = f"""
{C}
 ██╗   ██╗██╗   ██╗██╗      ██████╗ █████╗ ███╗   ██╗      ██╗  ██╗
 ██║   ██║██║   ██║██║     ██╔════╝██╔══██╗████╗  ██║      ╚██╗██╔╝
 ██║   ██║██║   ██║██║     ██║     ███████║██╔██╗ ██║       ╚███╔╝ 
 ╚██╗ ██╔╝██║   ██║██║     ██║     ██╔══██║██║╚██╗██║       ██╔██╗ 
  ╚████╔╝ ╚██████╔╝███████╗╚██████╗██║  ██║██║ ╚████║      ██╔╝ ██╗
   ╚═══╝   ╚═════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝      ╚═╝  ╚═╝
{W}
{Y}         CYBERWAR CTF AUTO-SOLVER | All 9 Categories{W}
"""

# ─── FLAG PATTERNS ────────────────────────────────────────
FLAG_PATTERNS = [
    r'(?:flag|FLAG|CTF|ctf|CYBERWAR|cyberwar|picoCTF)\{[^}]+\}',
    r'[A-Z0-9]{3,}\{[^}]+\}',
]

def find_flags(text):
    found = []
    for p in FLAG_PATTERNS:
        found += re.findall(p, str(text))
    return list(set(found))

def print_flags(flags, source=""):
    if flags:
        for f in flags:
            print(f"\n{Y}{'='*50}{W}")
            print(f"{G}[🚩 FLAG FOUND]{W} from {source}")
            print(f"{Y}  >>> {f} <<<{W}")
            print(f"{Y}{'='*50}{W}")
        return True
    return False

def run_cmd(cmd):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return r.stdout + r.stderr
    except Exception as e:
        return str(e)

def tool_exists(tool):
    return run_cmd(f"which {tool}").strip() != ""

# ─── MODULE 1: CRYPTOGRAPHY ───────────────────────────────
def module_crypto(data=""):
    print(f"\n{C}[*] CRYPTOGRAPHY MODULE{W}")
    if not data:
        data = input("Paste encoded string: ").strip()
    
    results = {}

    # Base64
    try:
        dec = base64.b64decode(data + "==").decode('utf-8', errors='ignore')
        results['Base64'] = dec
    except: pass

    # Base32
    try:
        dec = base64.b32decode(data + "======").decode('utf-8', errors='ignore')
        results['Base32'] = dec
    except: pass

    # Hex
    if re.match(r'^[0-9a-fA-F\s]+$', data):
        try:
            dec = bytes.fromhex(data.replace(" ","")).decode('utf-8', errors='ignore')
            results['Hex'] = dec
        except: pass

    # ROT13
    results['ROT13'] = data.translate(str.maketrans(
        'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
        'NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm'))

    # ROT47
    rot47 = ''.join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c for c in data)
    results['ROT47'] = rot47

    # Caesar brute force
    for shift in range(1, 26):
        dec = ''.join(chr((ord(c)-65+shift)%26+65) if c.isupper() else
                      chr((ord(c)-97+shift)%26+97) if c.islower() else c for c in data)
        results[f'Caesar-{shift}'] = dec

    # Binary
    if re.match(r'^[01\s]+$', data):
        try:
            bits = data.replace(" ","")
            dec = ''.join(chr(int(bits[i:i+8],2)) for i in range(0,len(bits)-7,8))
            results['Binary'] = dec
        except: pass

    # URL decode
    try:
        from urllib.parse import unquote
        results['URL'] = unquote(data)
    except: pass

    # Morse
    MORSE = {'.-':'A','-...':'B','-.-.':'C','-..':'D','.':'E','..-.':'F','--.':'G','....':'H',
             '..':'I','.---':'J','-.-':'K','.-..':'L','--':'M','-.':'N','---':'O','.--.':'P',
             '--.-':'Q','.-.':'R','...':'S','-':'T','..-':'U','...-':'V','.--':'W','-..-':'X',
             '-.--':'Y','--..':'Z','-----':'0','.----':'1','..---':'2','...--':'3','....-':'4',
             '.....':'5','-....':'6','--...':'7','---..':'8','----.':'9'}
    if re.match(r'^[.\-\s/]+$', data):
        try:
            words = data.strip().split('/')
            dec = ' '.join(''.join(MORSE.get(c,'?') for c in w.strip().split()) for w in words)
            results['Morse'] = dec
        except: pass

    # Atbash
    results['Atbash'] = ''.join(chr(219-ord(c)) if c.isupper() else
                                chr(219-ord(c)) if c.islower() else c for c in data)

    # Print results + check flags
    any_flag = False
    for method, decoded in results.items():
        flags = find_flags(decoded)
        if flags:
            print_flags(flags, f"Crypto/{method}")
            any_flag = True
        else:
            # Only show non-garbage results
            printable = sum(c in string.printable for c in decoded)
            if decoded and len(decoded) > 0 and printable/max(len(decoded),1) > 0.7:
                print(f"  {G}[{method}]{W} {decoded[:100]}")

    # Try Ciphey if installed
    if tool_exists("ciphey"):
        print(f"\n{C}[*] Running Ciphey...{W}")
        out = run_cmd(f'echo "{data}" | ciphey -q')
        if out.strip():
            print(f"  {G}[Ciphey]{W} {out.strip()[:200]}")
            flags = find_flags(out)
            if flags: print_flags(flags, "Ciphey")

    if not any_flag:
        print(f"  {Y}[!] No flag auto-found. Check results above manually.{W}")

# ─── MODULE 2: FORENSICS ──────────────────────────────────
def module_forensics(filepath=""):
    print(f"\n{C}[*] FORENSICS MODULE{W}")
    if not filepath:
        filepath = input("File path: ").strip()
    if not os.path.exists(filepath):
        print(f"{R}[!] File not found{W}"); return

    print(f"  {G}[+] File:{W} {filepath} ({os.path.getsize(filepath)} bytes)")

    # Magic bytes
    with open(filepath,'rb') as f:
        magic = f.read(16).hex()
    print(f"  {G}[+] Magic bytes:{W} {magic}")

    # file command
    out = run_cmd(f"file '{filepath}'")
    print(f"  {G}[+] Type:{W} {out.strip()}")

    # strings
    print(f"\n  {C}[*] Extracting strings...{W}")
    out = run_cmd(f"strings '{filepath}'")
    flags = find_flags(out)
    if print_flags(flags, "strings"):
        pass
    else:
        lines = [l for l in out.splitlines() if len(l) > 4][:30]
        for l in lines: print(f"    {l}")

    # exiftool
    if tool_exists("exiftool"):
        print(f"\n  {C}[*] Exiftool metadata...{W}")
        out = run_cmd(f"exiftool '{filepath}'")
        flags = find_flags(out)
        print_flags(flags, "exiftool")
        print(f"    {out[:500]}")

    # binwalk
    if tool_exists("binwalk"):
        print(f"\n  {C}[*] Binwalk scan...{W}")
        out = run_cmd(f"binwalk '{filepath}'")
        print(f"    {out[:500]}")
        if "zip" in out.lower() or "png" in out.lower() or "jpeg" in out.lower():
            print(f"  {Y}[!] Hidden files detected! Run: binwalk -e '{filepath}'{W}")

    # foremost
    if tool_exists("foremost"):
        print(f"\n  {C}[*] Foremost file carving...{W}")
        out = run_cmd(f"foremost -i '{filepath}' -o /tmp/foremost_out 2>&1")
        print(f"    {out[:300]}")

    # Read as text and search
    try:
        content = open(filepath,'r',errors='ignore').read()
        flags = find_flags(content)
        print_flags(flags, "raw text")
    except: pass

# ─── MODULE 3: STEGANOGRAPHY ──────────────────────────────
def module_stego(filepath=""):
    print(f"\n{C}[*] STEGANOGRAPHY MODULE{W}")
    if not filepath:
        filepath = input("Image path: ").strip()
    if not os.path.exists(filepath):
        print(f"{R}[!] File not found{W}"); return

    # strings on image
    out = run_cmd(f"strings '{filepath}'")
    flags = find_flags(out)
    print_flags(flags, "strings in image")

    # steghide
    if tool_exists("steghide"):
        print(f"  {C}[*] Trying steghide with no password...{W}")
        out = run_cmd(f"steghide extract -sf '{filepath}' -p '' -f 2>&1")
        print(f"    {out}")
        flags = find_flags(out)
        print_flags(flags, "steghide")

    # stegseek
    if tool_exists("stegseek"):
        print(f"  {C}[*] Running stegseek...{W}")
        out = run_cmd(f"stegseek '{filepath}' /usr/share/wordlists/rockyou.txt 2>&1")
        print(f"    {out[:300]}")
        flags = find_flags(out)
        print_flags(flags, "stegseek")

    # zsteg for PNG
    if tool_exists("zsteg") and filepath.lower().endswith('.png'):
        print(f"  {C}[*] Running zsteg...{W}")
        out = run_cmd(f"zsteg '{filepath}'")
        flags = find_flags(out)
        print_flags(flags, "zsteg")
        print(f"    {out[:500]}")

    # exiftool
    if tool_exists("exiftool"):
        out = run_cmd(f"exiftool '{filepath}'")
        flags = find_flags(out)
        print_flags(flags, "exiftool on image")

    # pngcheck
    if tool_exists("pngcheck") and filepath.lower().endswith('.png'):
        out = run_cmd(f"pngcheck -v '{filepath}'")
        print(f"  {G}[pngcheck]{W} {out[:300]}")

# ─── MODULE 4: WEB SECURITY ───────────────────────────────
def module_web(url=""):
    print(f"\n{C}[*] WEB SECURITY MODULE{W}")
    if not url:
        url = input("Target URL: ").strip()
    if not url.startswith("http"):
        url = "http://" + url

    if not HAS_REQUESTS:
        print(f"{R}[!] requests not installed: pip3 install requests{W}"); return

    # Basic request
    try:
        r = requests.get(url, timeout=10)
        print(f"  {G}[+] Status:{W} {r.status_code}")
        print(f"  {G}[+] Headers:{W}")
        for k,v in r.headers.items():
            print(f"      {k}: {v}")
            flags = find_flags(v)
            print_flags(flags, f"Header/{k}")

        # Search body for flags
        flags = find_flags(r.text)
        print_flags(flags, "page body")

        # Parse HTML
        soup = BeautifulSoup(r.text, 'html.parser')
        comments = soup.findAll(text=lambda t: isinstance(t, type(soup.find(text=True))))
        for c in soup.findAll(string=lambda text: '<!--' in str(text)):
            flags = find_flags(str(c))
            print_flags(flags, "HTML comments")

        hidden = soup.find_all('input', {'type':'hidden'})
        for h in hidden:
            print(f"  {Y}[Hidden Input]{W} name={h.get('name')} value={h.get('value')}")
            flags = find_flags(str(h))
            print_flags(flags, "hidden input")

    except Exception as e:
        print(f"  {R}[!] Error: {e}{W}")

    # Auto checks
    paths = ['/robots.txt','/sitemap.xml','/.git/HEAD','/.htaccess',
             '/backup.zip','/admin','/login','/flag.txt','/secret.txt',
             '/api/flag','/?id=1\'','/flag','/hidden']
    print(f"\n  {C}[*] Checking common paths...{W}")
    for path in paths:
        try:
            r2 = requests.get(url+path, timeout=5)
            if r2.status_code in [200, 403]:
                print(f"  {G}[{r2.status_code}]{W} {url+path}")
                flags = find_flags(r2.text)
                print_flags(flags, path)
        except: pass

    # gobuster
    if tool_exists("gobuster"):
        wl = "/usr/share/wordlists/dirb/common.txt"
        if os.path.exists(wl):
            print(f"\n  {C}[*] Running gobuster...{W}")
            out = run_cmd(f"gobuster dir -u {url} -w {wl} -q -t 20 2>&1 | head -30")
            print(f"    {out}")

# ─── MODULE 5: BINARY / RE ────────────────────────────────
def module_binary(filepath=""):
    print(f"\n{C}[*] BINARY / REVERSE ENGINEERING MODULE{W}")
    if not filepath:
        filepath = input("Binary path: ").strip()
    if not os.path.exists(filepath):
        print(f"{R}[!] File not found{W}"); return

    # file info
    print(f"  {G}[+] file:{W} {run_cmd(f'file {filepath}').strip()}")

    # strings
    print(f"\n  {C}[*] Strings (filtered)...{W}")
    out = run_cmd(f"strings '{filepath}'")
    flags = find_flags(out)
    print_flags(flags, "strings in binary")
    interesting = [l for l in out.splitlines() if any(k in l.lower() for k in ['flag','pass','secret','key','token','admin'])]
    for l in interesting[:20]: print(f"    {Y}{l}{W}")

    # ltrace / strace hints
    print(f"\n  {Y}[*] Hints:{W}")
    print(f"    Run: ltrace ./{os.path.basename(filepath)}")
    print(f"    Run: strace ./{os.path.basename(filepath)}")
    print(f"    Run: gdb ./{os.path.basename(filepath)}")
    print(f"    Run: radare2 -A ./{os.path.basename(filepath)}")

    # checksec
    if tool_exists("checksec"):
        print(f"\n  {C}[*] checksec:{W}")
        print(run_cmd(f"checksec --file='{filepath}'"))

    # readelf
    out = run_cmd(f"readelf -h '{filepath}' 2>&1")
    print(f"\n  {G}[readelf]{W} {out[:300]}")

# ─── MODULE 6: HASH CRACKER ───────────────────────────────
def module_hash(h=""):
    print(f"\n{C}[*] HASH CRACKER MODULE{W}")
    if not h:
        h = input("Hash: ").strip()

    # Identify
    types = {32:'MD5', 40:'SHA1', 56:'SHA224', 64:'SHA256', 96:'SHA384', 128:'SHA512'}
    htype = types.get(len(h), "Unknown")
    print(f"  {G}[+] Detected:{W} {htype} ({len(h)} chars)")

    # john
    if tool_exists("john"):
        tmp = "/tmp/hash_vulcan.txt"
        with open(tmp,'w') as f: f.write(h+"\n")
        wl = "/usr/share/wordlists/rockyou.txt"
        if os.path.exists(wl):
            print(f"  {C}[*] Running john...{W}")
            out = run_cmd(f"john {tmp} --wordlist={wl} --format=raw-{htype.lower()} 2>&1")
            print(f"    {out[:300]}")
            out2 = run_cmd(f"john {tmp} --show 2>&1")
            flags = find_flags(out2)
            print_flags(flags, "john")
            print(f"    {out2}")

    # hashcat
    HASHCAT_MODES = {'MD5':'0','SHA1':'100','SHA256':'1400','SHA512':'1700'}
    if tool_exists("hashcat") and htype in HASHCAT_MODES:
        print(f"  {Y}[*] Hashcat command:{W}")
        print(f"    hashcat -m {HASHCAT_MODES[htype]} {h} /usr/share/wordlists/rockyou.txt")

    print(f"\n  {Y}[*] Online lookup:{W}")
    print(f"    https://crackstation.net/  (paste: {h})")
    print(f"    https://hashes.com/en/decrypt/hash")

# ─── MODULE 7: NETWORK / PCAP ────────────────────────────
def module_pcap(filepath=""):
    print(f"\n{C}[*] NETWORK / PCAP MODULE{W}")
    if not filepath:
        filepath = input("PCAP file path: ").strip()
    if not os.path.exists(filepath):
        print(f"{R}[!] File not found{W}"); return

    if tool_exists("tshark"):
        print(f"  {C}[*] tshark - extracting strings...{W}")
        out = run_cmd(f"tshark -r '{filepath}' -Y 'http' -T fields -e http.file_data 2>&1 | head -50")
        flags = find_flags(out)
        print_flags(flags, "tshark http")

        out2 = run_cmd(f"tshark -r '{filepath}' 2>&1 | head -30")
        print(f"    {out2}")

        out3 = run_cmd(f"tshark -r '{filepath}' -T fields -e data.data 2>&1 | head -30")
        flags = find_flags(out3)
        print_flags(flags, "tshark raw data")
    else:
        print(f"  {Y}[!] tshark not found. Install: sudo apt install tshark{W}")

    # strings on pcap
    out = run_cmd(f"strings '{filepath}'")
    flags = find_flags(out)
    print_flags(flags, "strings in pcap")

# ─── MODULE 8: BLOCKCHAIN ────────────────────────────────
def module_blockchain():
    print(f"\n{C}[*] BLOCKCHAIN MODULE{W}")
    print(f"""
  {Y}Common Blockchain CTF Techniques:{W}

  1. {G}Read contract storage:{W}
     web3.eth.getStorageAt(contract_addr, slot)

  2. {G}Decode transaction input data:{W}
     web3.eth.getTransaction(tx_hash)

  3. {G}Check for reentrancy / integer overflow:{W}
     Review Solidity source in challenge

  4. {G}Etherscan lookup:{W}
     https://etherscan.io/address/<contract>

  5. {G}Tenderly debugger:{W}
     https://tenderly.co

  6. {G}Python web3 template:{W}
     from web3 import Web3
     w3 = Web3(Web3.HTTPProvider('RPC_URL'))
     storage = w3.eth.get_storage_at(addr, 0)
     print(storage)
""")

# ─── MODULE 9: SYSTEM HARDENING ──────────────────────────
def module_syshard():
    print(f"\n{C}[*] SYSTEM HARDENING / PRIVESC MODULE{W}")
    print(f"  {C}[*] Running privilege escalation checks...{W}")

    checks = [
        ("SUID binaries", "find / -perm -4000 2>/dev/null"),
        ("Sudo rights", "sudo -l 2>/dev/null"),
        ("World-writable files", "find / -perm -0002 -type f 2>/dev/null | head -20"),
        ("Cron jobs", "cat /etc/crontab 2>/dev/null"),
        ("Running services", "ps aux 2>/dev/null | head -20"),
        ("Environment vars", "env 2>/dev/null"),
        ("/etc/passwd", "cat /etc/passwd"),
        ("Capabilities", "getcap -r / 2>/dev/null"),
    ]

    for name, cmd in checks:
        print(f"\n  {G}[{name}]{W}")
        out = run_cmd(cmd)
        flags = find_flags(out)
        print_flags(flags, name)
        if out.strip():
            print(f"    {out[:300]}")

    print(f"\n  {Y}[*] Run linpeas for full analysis:{W}")
    print(f"    curl -L https://github.com/peass-ng/PEASS-ng/releases/latest/download/linpeas.sh | sh")

# ─── MAIN MENU ────────────────────────────────────────────
def main():
    print(BANNER)

    MODULES = {
        '1': ('Cryptography (Auto-decode ciphers)', module_crypto),
        '2': ('Forensics (File analysis)', module_forensics),
        '3': ('Steganography (Hidden in images)', module_stego),
        '4': ('Web Security (URL/HTML scan)', module_web),
        '5': ('Binary / Reverse Engineering', module_binary),
        '6': ('Hash Cracker (john/hashcat)', module_hash),
        '7': ('Network / PCAP Analysis', module_pcap),
        '8': ('Blockchain Security', module_blockchain),
        '9': ('System Hardening / PrivEsc', module_syshard),
        '0': ('Exit', None),
    }

    while True:
        print(f"\n{C}{'─'*50}{W}")
        print(f"{Y}  SELECT MODULE:{W}")
        for k,v in MODULES.items():
            print(f"  {G}[{k}]{W} {v[0]}")
        print(f"{C}{'─'*50}{W}")

        choice = input(f"\n{C}vulcan-x>{W} ").strip()

        if choice == '0':
            print(f"\n{Y}[*] Good luck at CYBERWAR! 🚩{W}\n")
            break
        elif choice in MODULES and MODULES[choice][1]:
            MODULES[choice][1]()
        else:
            print(f"{R}[!] Invalid choice{W}")

if __name__ == '__main__':
    main()
