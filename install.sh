#!/data/data/com.termux/files/usr/bin/bash
# install.sh - ELFCrack v7.0 quick installer for Termux

set -e

echo "=============================================="
echo "  ELFCrack v7.0 - Installer"
echo "=============================================="
echo ""

if ! command -v apt >/dev/null 2>&1; then
    echo "[!] This installer is for Termux."
    echo "[*] On Linux, install manually:"
    echo "    sudo apt install python3 binutils radare2 file"
    exit 1
fi

echo "[*] Updating repositories…"
# apt update -y >/dev/null 2>&1 || true

echo "[*] Installing required dependencies…"
apt install -y python3 binutils radare2 file

echo ""
read -p "Install optional dependencies (yara, binwalk)? [y/N]: " OPT
if [ "$OPT" = "y" ] || [ "$OPT" = "Y" ]; then
    apt install -y yara || true
    pip install binwalk || true
fi

echo ""
echo "[+] Installation complete."
echo ""
echo "[*] Run the tool with:"
echo "    python v7.0-elfcrack.py"
echo ""
