# ELFCrack

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-termux%20%7C%20linux-lightgrey.svg)]()
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![No Root](https://img.shields.io/badge/root-not%20required-success.svg)]()

**ELFCrack** is a binary analysis framework written in Python for Termux (no root required) that bundles **24 modules** for reversing, forensics, DLP and DLP analysis into a single interactive CLI with a Metasploit-style menu. Each module ships with an extended guide, and every module exposes both a **normal** and a **full** execution mode.

---

## Features

- **24 modules** in a Metasploit-style menu
- **Multi-architecture**: x86, x86_64, ARM, AArch64, MIPS, RISC-V
- **No root required**: runs on Termux and any Linux with Python 3
- **Per-module submenu**: `run` / `guide` / `full` / `back`
- **Extended guides**: every module displays an ASCII diagram and flag table
- **`full` mode**: deeper analysis than the normal mode, all in one `.txt`
- **`txt` output**: every analysis is saved with a timestamp
- **Multi-format**: ELF, PE, Mach-O, `.o`, `.a`, `.so`

---

## Modules

### Reversing
| # | Module | Description |
|---|--------|-------------|
| 01 | `objdump` | Disassembly and headers |
| 07 | `radare2` | Interactive analysis |
| 08 | `decompile` | C pseudocode (via r2ghidra/pdc) |
| 11 | `sections` | Section map with visual bars |
| 12 | `imports` | Imported functions |
| 13 | `exports` | Exported functions |
| 14 | `relocs` | Relocations |
| 15 | `dynamic` | Dynamic info (NEEDED, SONAME, RPATH) |
| 16 | `notes` | ELF notes (build-id, ABI) |

### Text extraction
| # | Module | Description |
|---|--------|-------------|
| 02 | `strings` | Printable strings |
| 03 | `ascii` | Full readable dump (3 modes) |
| 17 | `hexdump` | Hex + ASCII dump |
| 22 | `strings_utf16` | UTF-16 strings (Java/Windows) |

### ELF structure
| # | Module | Description |
|---|--------|-------------|
| 09 | `readelf` | Complete ELF headers |
| 10 | `nm` | Symbol table |

### Forensics
| # | Module | Description |
|---|--------|-------------|
| 06 | `forense` | Hash + metadata |
| 20 | `hashes` | MD5/SHA1/SHA256/SHA512/SHA3/BLAKE2 |
| 04 | `entropia` | Encryption / packer detection |

### DLP
| # | Module | Description |
|---|--------|-------------|
| 05 | `dlp` | Detects masked PAN, emails, URLs, JWTs, AWS keys, Google API keys, PEM, credentials, base64 |

### Malware
| # | Module | Description |
|---|--------|-------------|
| 18 | `binwalk` | Embedded files |
| 19 | `yara` | Rule-based scanning |
| 21 | `packer` | Detects UPX, Themida, VMProtect, ASPack… |
| 23 | `syscalls` | Static syscall detection |

### Comparison
| # | Module | Description |
|---|--------|-------------|
| 24 | `diff` | Compare two binaries |

---

## Installation

### Termux

```bash
pkg update && pkg upgrade
pkg install python binutils radare2 file
git clone https://github.com/Yahveh-666/ELFCrack.git
cd elfcrack
chmod +x install.sh
./install.sh

```
### Kali Linux / Debian / Ubuntu
```bash
apt update && apt upgrade -y
git clone https://github.com/Yahveh-666/ELFCrack.git
cd ELFCrack
bash install.sh
python3 v7.0-elfcrack.py
