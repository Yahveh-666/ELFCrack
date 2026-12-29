#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ELFCrack v7.0 - Binary Analysis Framework
24 modules · Reversing · Forensics · DLP · Malware
Visual style v4 + submenus per module (run / guide / full)
No login · No encryption · Termux-ready · Linux ARM64/AMD64
"""

import os
import re
import sys
import math
import shutil
import hashlib
import subprocess
from datetime import datetime

# ============ COLORS (v4 palette) ============
class C:
    RED     = '\033[91m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    BLUE    = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN    = '\033[96m'
    WHITE   = '\033[97m'
    BOLD    = '\033[1m'
    DIM     = '\033[2m'
    RESET   = '\033[0m'

# ============ BANNER (v4 style) ============
def banner():
    os.system('clear' if os.name != 'nt' else 'cls')
    print(f"""{C.RED}{C.BOLD}
   ███████╗██╗     ███████╗ ██████╗██████╗  █████╗  ██████╗██╗  ██╗
   ██╔════╝██║     ██╔════╝██╔════╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝
   █████╗  ██║     █████╗  ██║     ██████╔╝███████║██║     █████╔╝
   ██╔══╝  ██║     ██╔══╝  ██║     ██╔══██╗██╔══██║██║     ██╔═██╗
   ███████╗███████╗██║     ╚██████╗██║  ██║██║  ██║╚██████╗██║  ██╗
   ╚══════╝╚══════╝╚═╝      ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

	By: Yahveh
	ROOT: Not Require
	Status: Free

{C.RESET}""")
    print(f"{C.CYAN}{'='*66}{C.RESET}")
    print(f"{C.WHITE}{C.BOLD}      ELFCrack v7.0 · Binary Analysis Framework{C.RESET}")
    print(f"{C.YELLOW}      24 modules · x86_64 · aarch64 · ARM · MIPS{C.RESET}")
    print(f"{C.CYAN}{'='*66}{C.RESET}")
    print(f"{C.DIM}      Host: {sys.platform} · Python {sys.version.split()[0]}{C.RESET}")
    print(f"{C.CYAN}{'='*66}{C.RESET}\n")

# ============ UTILITIES ============
def verificar(tool, package):
    if shutil.which(tool) is None:
        print(f"{C.YELLOW}[!] {tool} not installed → pkg install {package}{C.RESET}")
        return False
    return True

def arch_detect(path):
    try:
        return subprocess.run(["file", path], capture_output=True,
                              text=True).stdout.strip()
    except Exception:
        return "unknown"

def pedir_ruta():
    r = input(f"{C.CYAN}Binary path{C.RESET} {C.WHITE}> {C.RESET}").strip()
    if not os.path.isfile(r):
        print(f"{C.RED}[!] Does not exist: {r}{C.RESET}")
        return None
    return r

def auto_salida(path, prefix):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{os.path.basename(path)}_{ts}.txt"

def pedir_salida(path, prefix):
    s = input(f"{C.CYAN}Output (ENTER=auto){C.RESET} {C.WHITE}> {C.RESET}").strip()
    return s if s else auto_salida(path, prefix)

def encabezado(f, module, path, cmd=""):
    f.write(f"# ELFCrack v7.0 - {module}\n")
    f.write(f"# Date:    {datetime.now()}\n")
    f.write(f"# File:    {path}\n")
    f.write(f"# Arch:    {arch_detect(path)}\n")
    if cmd:
        f.write(f"# Command: {cmd}\n")
    f.write("=" * 72 + "\n\n")

def shannon(data):
    if not data: return 0.0
    freq = [0]*256
    for b in data: freq[b] += 1
    n = len(data)
    return -sum((c/n)*math.log2(c/n) for c in freq if c)

def pausar():
    input(f"\n{C.DIM}ENTER to continue…{C.RESET}")

def run_tool(cmd, output, module, path):
    print(f"\n{C.CYAN}[*] {C.WHITE}{' '.join(cmd)}{C.RESET}")
    try:
        with open(output, "w", errors="replace") as f:
            encabezado(f, module, path, " ".join(cmd))
            p = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True,
                                 errors="replace")
            n = 0
            for l in p.stdout:
                f.write(l); n += 1
                if n % 1000 == 0: print(f"{C.DIM}  ...{n}{C.RESET}")
            p.wait()
        print(f"{C.GREEN}[+] Done: {output} ({n} lines, {os.path.getsize(output)} B){C.RESET}")
    except FileNotFoundError:
        print(f"{C.RED}[!] {cmd[0]} not found{C.RESET}")
    except Exception as e:
        print(f"{C.RED}[!] Error: {e}{C.RESET}")

# ============================================================
# MODULES - Normal + Full version
# ============================================================

# ---------- [01] objdump ----------
def run_objdump(path, output):
    flags = input(f"{C.CYAN}Flags (ENTER=-d -x):{C.RESET} {C.WHITE}> {C.RESET}").strip()
    fl = flags.split() if flags else ["-d", "-x"]
    run_tool(["objdump"] + fl + [path], output, "objdump", path)

def full_objdump(path, output):
    with open(output, "w", errors="replace") as f:
        encabezado(f, "objdump FULL", path)
        f.write("### FULL STRUCTURE\n\n")
        for label, cmd in [
            ("HEADERS", ["objdump","-f",path]),
            ("SECTIONS", ["objdump","-h",path]),
            ("SYMBOLS",  ["objdump","-t",path]),
            ("DISASSEMBLY", ["objdump","-d","-M","intel",path]),
        ]:
            f.write(f"\n{'='*72}\n## {label}\n{'='*72}\n\n")
            try:
                out = subprocess.run(cmd, capture_output=True, text=True,
                                     errors="replace").stdout
                f.write(out)
            except Exception as e:
                f.write(f"[!] {e}\n")
    print(f"{C.GREEN}[+] Full objdump: {output}{C.RESET}")

# ---------- [02] strings ----------
def run_strings(path, output):
    n = input(f"{C.CYAN}Minimum length (ENTER=6):{C.RESET} {C.WHITE}> {C.RESET}").strip() or "6"
    run_tool(["strings","-a","-n",n,path], output, "strings", path)

def full_strings(path, output):
    data = open(path, "rb").read()
    with open(output, "w", errors="replace") as f:
        encabezado(f, "strings FULL", path)
        f.write("### STRINGS BY LENGTH\n\n")
        for minlen in [4, 6, 8, 10, 12, 16, 20, 30]:
            f.write(f"\n--- length >= {minlen} ---\n")
            buf = []
            count = 0
            for b in data:
                if 0x20 <= b <= 0x7E or b == 0x09:
                    buf.append(chr(b))
                else:
                    if len(buf) >= minlen:
                        f.write("".join(buf) + "\n")
                        count += 1
                    buf = []
            if len(buf) >= minlen:
                f.write("".join(buf) + "\n")
                count += 1
            f.write(f"({count} strings)\n")
    print(f"{C.GREEN}[+] Full strings: {output}{C.RESET}")

# ---------- [03] ascii ----------
def run_ascii(path, output):
    mode = input(f"{C.CYAN}Mode [1=strings, 2=block, 3=newlines] (ENTER=3):{C.RESET} {C.WHITE}> {C.RESET}").strip() or "3"
    data = open(path, "rb").read()
    with open(output, "w", errors="replace") as f:
        encabezado(f, "ascii", path, f"mode={mode}")
        f.write(f"# Total bytes: {len(data)}\n\n")
        if mode == "1":
            buf = []
            for b in data:
                if 0x20 <= b <= 0x7E or b == 0x09: buf.append(chr(b))
                else:
                    if len(buf) >= 4: f.write("".join(buf)+"\n")
                    buf = []
            if len(buf) >= 4: f.write("".join(buf)+"\n")
        elif mode == "2":
            f.write("".join(chr(b) for b in data if 0x20 <= b <= 0x7E))
        else:
            for b in data:
                if b == 0x0A: f.write("\n")
                elif b == 0x09: f.write("\t")
                elif 0x20 <= b <= 0x7E: f.write(chr(b))
                else: f.write(" ")
    print(f"{C.GREEN}[+] ascii: {output}{C.RESET}")

def full_ascii(path, output):
    data = open(path, "rb").read()
    with open(output, "w", errors="replace") as f:
        encabezado(f, "ascii FULL", path)
        f.write("### MODE 1: STRINGS\n\n")
        buf = []
        for b in data:
            if 0x20 <= b <= 0x7E or b == 0x09: buf.append(chr(b))
            else:
                if len(buf) >= 4: f.write("".join(buf)+"\n")
                buf = []
        if len(buf) >= 4: f.write("".join(buf)+"\n")
        f.write("\n\n### MODE 2: CONTINUOUS BLOCK\n\n")
        f.write("".join(chr(b) for b in data if 0x20 <= b <= 0x7E))
        f.write("\n\n### MODE 3: WITH REAL NEWLINES\n\n")
        for b in data:
            if b == 0x0A: f.write("\n")
            elif b == 0x09: f.write("\t")
            elif 0x20 <= b <= 0x7E: f.write(chr(b))
            else: f.write(" ")
    print(f"{C.GREEN}[+] Full ascii: {output}{C.RESET}")

# ---------- [04] entropy ----------
def run_entropia(path, output):
    bl = input(f"{C.CYAN}Block size (ENTER=256):{C.RESET} {C.WHITE}> {C.RESET}").strip() or "256"
    block = int(bl)
    data = open(path, "rb").read()
    with open(output, "w") as f:
        encabezado(f, "entropy", path, f"block={block}")
        f.write(f"# Size: {len(data)} bytes\n")
        f.write(f"# {'Offset':<12}{'Entropy':<10}Bar\n")
        for i in range(0, len(data), block):
            h = shannon(data[i:i+block])
            bar = "▓"*int(h*2) + "░"*(16-int(h*2))
            f.write(f"0x{i:08x}  {h:6.3f}    {bar}\n")
    print(f"{C.GREEN}[+] Entropy: {output}{C.RESET}")

def full_entropia(path, output):
    data = open(path, "rb").read()
    with open(output, "w") as f:
        encabezado(f, "entropy FULL", path)
        f.write(f"# Size: {len(data)} bytes\n\n")
        f.write("### MULTI-BLOCK MAP\n\n")
        for block in [64, 128, 256, 512, 1024]:
            f.write(f"\n--- Block of {block} bytes ---\n")
            high = 0
            for i in range(0, len(data), block):
                h = shannon(data[i:i+block])
                if h >= 7.5: high += 1
                if i % (block*16) == 0:
                    bar = "▓"*int(h*2) + "░"*(16-int(h*2))
                    f.write(f"0x{i:08x}  {h:6.3f}  {bar}\n")
            f.write(f"Encrypted blocks (>=7.5): {high}\n")
    print(f"{C.GREEN}[+] Full entropy: {output}{C.RESET}")

# ---------- [05] dlp ----------
def run_dlp(path, output):
    out = subprocess.run(["strings","-a","-n","6", path],
                         capture_output=True, text=True,
                         errors="replace").stdout
    patterns = {
        "Masked PAN": re.compile(r"\b\d{4}[\*\-\s]{4,}\d{4}\b"),
        "Email":           re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
        "URL":             re.compile(r"https?://[\w./\-?=&%#]+"),
        "IPv4":            re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "MD5/SHA":         re.compile(r"\b[a-fA-F0-9]{32,64}\b"),
        "JWT":             re.compile(r"\beyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\b"),
        "AWS key":         re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        "Google API":      re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
        "Private PEM":     re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"),
        "Credential":      re.compile(r"(?i)\b(password|passwd|pwd|user|token|secret|api_?key)\s*[:=]\s*\S+"),
    }
    findings = {k: [] for k in patterns}
    for line in out.splitlines():
        for name, pat in patterns.items():
            for m in pat.finditer(line):
                findings[name].append(m.group().strip())
    with open(output, "w") as f:
        encabezado(f, "DLP", path)
        for name, items in findings.items():
            f.write(f"\n### {name} ({len(items)})\n")
            for it in items[:200]: f.write(f"  {it}\n")
    print(f"{C.GREEN}[+] DLP: {output}{C.RESET}")

def full_dlp(path, output):
    run_dlp(path, output)
    # Add summary
    with open(output, "a") as f:
        f.write("\n\n=== DLP SUMMARY ===\n\n")
        f.write("This module detects sensitive patterns.\n")
        f.write("For full audit, cross with forensics + hashes.\n")

# ---------- [06] forensics ----------
def run_forense(path, output):
    data = open(path,"rb").read()
    tipo = subprocess.run(["file","-b",path],capture_output=True,text=True).stdout.strip()
    with open(output,"w") as f:
        encabezado(f, "forensics", path)
        f.write(f"Path:       {os.path.abspath(path)}\n")
        f.write(f"Size:       {len(data)} bytes\n")
        f.write(f"Permissions: {oct(os.stat(path).st_mode)[-3:]}\n")
        f.write(f"mtime:      {datetime.fromtimestamp(os.stat(path).st_mtime)}\n")
        f.write(f"Type:       {tipo}\n")
        f.write(f"MD5:        {hashlib.md5(data).hexdigest()}\n")
        f.write(f"SHA1:       {hashlib.sha1(data).hexdigest()}\n")
        f.write(f"SHA256:     {hashlib.sha256(data).hexdigest()}\n")
        f.write(f"Entropy:    {shannon(data):.4f}\n")
        f.write(f"Bytes 0x00: {data.count(0)}\n")
    print(f"{C.GREEN}[+] Forensics: {output}{C.RESET}")

def full_forense(path, output):
    run_forense(path, output)
    data = open(path,"rb").read()
    with open(output,"a") as f:
        f.write("\n\n=== EXTENDED HASHES ===\n\n")
        f.write(f"SHA224:    {hashlib.sha224(data).hexdigest()}\n")
        f.write(f"SHA384:    {hashlib.sha384(data).hexdigest()}\n")
        f.write(f"SHA512:    {hashlib.sha512(data).hexdigest()}\n")
        try:
            f.write(f"SHA3-256:  {hashlib.sha3_256(data).hexdigest()}\n")
            f.write(f"BLAKE2b:   {hashlib.blake2b(data).hexdigest()}\n")
            f.write(f"BLAKE2s:   {hashlib.blake2s(data).hexdigest()}\n")
        except Exception: pass
        f.write(f"\nNon-zero bytes: {len(data)-data.count(0)}\n")

# ---------- [07] radare2 ----------
def run_radare2(path, output):
    if not verificar("r2","radare2"): return
    cmds = "iI;ii;ie;iS;afl;pdf @ main"
    run_tool(["r2","-A","-q","-c",cmds,path], output, "radare2", path)

def full_radare2(path, output):
    if not verificar("r2","radare2"): return
    cmds = ("iI;ii;ie;is;iS;iz;izz;ia;afl;"
            "pdf @ main;pdf @ entry0;"
            "axt @ main;axt @ sym.imp.printf")
    run_tool(["r2","-A","-q","-c",cmds,path], output, "radare2 FULL", path)

# ---------- [08] decompile ----------
def run_decompile(path, output):
    if not verificar("r2","radare2"): return
    cmds = "aaa;afl;pdg @ main || pdc @ main || pdf @ main"
    run_tool(["r2","-A","-q","-c",cmds,path], output, "decompile", path)

def full_decompile(path, output):
    if not verificar("r2","radare2"): return
    cmds = ("aaa;afl;"
            "pdg @ main || pdc @ main;"
            "pdg @ entry0 || pdf @ entry0")
    run_tool(["r2","-A","-q","-c",cmds,path], output, "decompile FULL", path)

# ---------- [09] readelf ----------
def run_readelf(path, output):
    run_tool(["readelf","-a",path], output, "readelf", path)

def full_readelf(path, output):
    with open(output,"w", errors="replace") as f:
        encabezado(f, "readelf FULL", path)
        for label, flag in [
            ("HEADER", "-h"), ("SECTIONS", "-S"),
            ("PROGRAM HEADERS", "-l"), ("SYMBOLS", "-s"),
            ("DYNAMIC", "-d"), ("RELOCS", "-r"),
            ("NOTES", "-n"), ("VERSION INFO", "-V"),
        ]:
            f.write(f"\n{'='*72}\n## {label}\n{'='*72}\n\n")
            try:
                out = subprocess.run(["readelf",flag,path],
                                     capture_output=True, text=True).stdout
                f.write(out)
            except Exception as e:
                f.write(f"[!] {e}\n")
    print(f"{C.GREEN}[+] Full readelf: {output}{C.RESET}")

# ---------- [10] nm ----------
def run_nm(path, output):
    run_tool(["nm","-a","-C","--defined-only",path], output, "nm", path)

def full_nm(path, output):
    with open(output,"w", errors="replace") as f:
        encabezado(f, "nm FULL", path)
        for label, flag in [
            ("ALL", "-a"), ("DEFINED", "--defined-only"),
            ("UNDEFINED", "--undefined-only"), ("DYNAMIC", "-D"),
        ]:
            f.write(f"\n{'='*72}\n## {label}\n{'='*72}\n\n")
            try:
                out = subprocess.run(["nm",flag,"-C",path],
                                     capture_output=True, text=True).stdout
                f.write(out)
            except Exception as e:
                f.write(f"[!] {e}\n")
    print(f"{C.GREEN}[+] Full nm: {output}{C.RESET}")

# ---------- [11] sections ----------
def run_sections(path, output):
    with open(output,"w") as f:
        encabezado(f, "sections", path)
        out = subprocess.run(["readelf","-S","-W",path],
                             capture_output=True, text=True).stdout
        f.write(out)
        f.write("\n\n### VISUAL MAP\n\n")
        for line in out.splitlines():
            m = re.match(r'\s*\[\s*\d+\]\s+(\S+)\s+\S+\s+([0-9a-f]+)', line)
            if m:
                name, size = m.group(1), int(m.group(2), 16)
                if size > 0:
                    bar = "█" * min(50, max(1, size // 1024))
                    f.write(f"  {name:<20} {size:>10} bytes  {bar}\n")
    print(f"{C.GREEN}[+] Sections: {output}{C.RESET}")

def full_sections(path, output):
    run_sections(path, output)
    with open(output,"a") as f:
        f.write("\n\n=== HEXDUMP BY SECTION ===\n\n")
        try:
            out = subprocess.run(["objdump","-s",path],
                                 capture_output=True, text=True).stdout
            f.write(out[:50000])
        except Exception as e:
            f.write(f"[!] {e}\n")

# ---------- [12] imports ----------
def run_imports(path, output):
    with open(output,"w") as f:
        encabezado(f, "imports", path)
        out = subprocess.run(["readelf","--dyn-syms","-W",path],
                             capture_output=True, text=True).stdout
        f.write(out)
        f.write("\n\n### IMPORTS\n\n")
        for line in out.splitlines():
            if " UND " in line:
                p = line.split()
                if len(p) >= 8: f.write(f"  {p[7]}\n")
    print(f"{C.GREEN}[+] Imports: {output}{C.RESET}")

def full_imports(path, output):
    run_imports(path, output)

# ---------- [13] exports ----------
def run_exports(path, output):
    with open(output,"w") as f:
        encabezado(f, "exports", path)
        out = subprocess.run(["readelf","--dyn-syms","-W",path],
                             capture_output=True, text=True).stdout
        f.write(out)
        f.write("\n\n### EXPORTS\n\n")
        for line in out.splitlines():
            if " FUNC " in line and " UND " not in line:
                p = line.split()
                if len(p) >= 8: f.write(f"  {p[7]}\n")
    print(f"{C.GREEN}[+] Exports: {output}{C.RESET}")

def full_exports(path, output):
    run_exports(path, output)

# ---------- [14] relocs ----------
def run_relocs(path, output):
    run_tool(["readelf","-r","-W",path], output, "relocs", path)

def full_relocs(path, output):
    run_relocs(path, output)

# ---------- [15] dynamic ----------
def run_dynamic(path, output):
    run_tool(["readelf","-d","-W",path], output, "dynamic", path)

def full_dynamic(path, output):
    run_dynamic(path, output)

# ---------- [16] notes ----------
def run_notes(path, output):
    run_tool(["readelf","-n",path], output, "notes", path)

def full_notes(path, output):
    run_notes(path, output)

# ---------- [17] hexdump ----------
def run_hexdump(path, output):
    lim = input(f"{C.CYAN}Limit KB (ENTER=100):{C.RESET} {C.WHITE}> {C.RESET}").strip() or "100"
    limit = int(lim) * 1024
    data = open(path,"rb").read()[:limit]
    with open(output,"w") as f:
        encabezado(f, "hexdump", path, f"first {limit} bytes")
        for i in range(0, len(data), 16):
            chunk = data[i:i+16]
            hexa = " ".join(f"{b:02x}" for b in chunk)
            asc = "".join(chr(b) if 0x20 <= b <= 0x7E else "." for b in chunk)
            f.write(f"{i:08x}  {hexa:<48}  {asc}\n")
    print(f"{C.GREEN}[+] Hexdump: {output}{C.RESET}")

def full_hexdump(path, output):
    data = open(path,"rb").read()
    with open(output,"w") as f:
        encabezado(f, "hexdump FULL", path, f"{len(data)} bytes")
        for i in range(0, len(data), 16):
            chunk = data[i:i+16]
            hexa = " ".join(f"{b:02x}" for b in chunk)
            asc = "".join(chr(b) if 0x20 <= b <= 0x7E else "." for b in chunk)
            f.write(f"{i:08x}  {hexa:<48}  {asc}\n")
    print(f"{C.GREEN}[+] Full hexdump: {output}{C.RESET}")

# ---------- [18] binwalk ----------
def run_binwalk(path, output):
    if not verificar("binwalk","binwalk"): return
    run_tool(["binwalk",path], output, "binwalk", path)

def full_binwalk(path, output):
    if not verificar("binwalk","binwalk"): return
    run_tool(["binwalk","-e","--run-as=root",path], output, "binwalk FULL", path)

# ---------- [19] yara ----------
def run_yara(path, output):
    if not verificar("yara","yara"): return
    rules = input(f"{C.CYAN}Path to .yar file{C.RESET} {C.WHITE}> {C.RESET}").strip()
    if not os.path.isfile(rules):
        print(f"{C.RED}[!] Does not exist: {rules}{C.RESET}"); return
    run_tool(["yara",rules,path], output, "yara", path)

def full_yara(path, output):
    run_yara(path, output)

# ---------- [20] hashes ----------
def run_hashes(path, output):
    data = open(path,"rb").read()
    with open(output,"w") as f:
        encabezado(f, "hashes", path)
        f.write(f"File: {path}\nSize: {len(data)} bytes\n\n")
        f.write("MD5:     " + hashlib.md5(data).hexdigest() + "\n")
        f.write("SHA1:    " + hashlib.sha1(data).hexdigest() + "\n")
        f.write("SHA256:  " + hashlib.sha256(data).hexdigest() + "\n")
        f.write("SHA512:  " + hashlib.sha512(data).hexdigest() + "\n")
    print(f"{C.GREEN}[+] Hashes: {output}{C.RESET}")

def full_hashes(path, output):
    run_hashes(path, output)
    data = open(path,"rb").read()
    with open(output,"a") as f:
        f.write("\n\n=== EXTENDED ALGORITHMS ===\n\n")
        f.write("SHA224:  " + hashlib.sha224(data).hexdigest() + "\n")
        f.write("SHA384:  " + hashlib.sha384(data).hexdigest() + "\n")
        try:
            f.write("SHA3-256:" + hashlib.sha3_256(data).hexdigest() + "\n")
            f.write("SHA3-512:" + hashlib.sha3_512(data).hexdigest() + "\n")
            f.write("BLAKE2b: " + hashlib.blake2b(data).hexdigest() + "\n")
            f.write("BLAKE2s: " + hashlib.blake2s(data).hexdigest() + "\n")
        except Exception: pass

# ---------- [21] packer ----------
def run_packer(path, output):
    data = open(path,"rb").read()
    signatures = {
        "UPX": [b"UPX0",b"UPX1",b"UPX!"],
        "MPRESS": [b"MPRESS"], "ASPack": [b"ASPack"],
        "PECompact": [b"PEC2",b"PECompact"],
        "Themida": [b"Themida"], "VMProtect": [b".vmp0",b".vmp1"],
        "Enigma": [b"Enigma"], "Armadillo": [b"Armadillo"],
        "Petite": [b"Petite"], "NSPack": [b"NSPack"],
    }
    with open(output,"w") as f:
        encabezado(f, "packer", path)
        f.write(f"Global entropy: {shannon(data):.4f}\n")
        f.write(f"Null bytes:     {data.count(0)}\n\n")
        f.write("### SIGNATURES\n\n")
        hits = 0
        for name, sigs in signatures.items():
            for sig in sigs:
                if sig in data:
                    idx = data.find(sig)
                    f.write(f"  [+] {name:<12} at 0x{idx:08x}\n")
                    hits += 1; break
        if not hits:
            f.write("  [-] None detected\n")
    print(f"{C.GREEN}[+] Packer: {output}{C.RESET}")

def full_packer(path, output):
    run_packer(path, output)

# ---------- [22] strings_utf16 ----------
def run_strings_utf16(path, output):
    n = input(f"{C.CYAN}Minimum length (ENTER=4):{C.RESET} {C.WHITE}> {C.RESET}").strip() or "4"
    nmin = int(n)
    data = open(path,"rb").read()
    with open(output,"w", errors="replace") as f:
        encabezado(f, "strings_utf16", path, f"min={nmin}")
        f.write("### UTF-16 LE\n\n")
        i = 0
        while i < len(data)-1:
            buf = []
            while i < len(data)-1:
                b1, b2 = data[i], data[i+1]
                if b2 == 0 and 0x20 <= b1 <= 0x7E:
                    buf.append(chr(b1)); i += 2
                else: break
            if len(buf) >= nmin: f.write("".join(buf)+"\n")
            i += 1
    print(f"{C.GREEN}[+] UTF-16: {output}{C.RESET}")

def full_strings_utf16(path, output):
    run_strings_utf16(path, output)

# ---------- [23] syscalls ----------
def run_syscalls(path, output):
    x86_64 = {0:"read",1:"write",2:"open",3:"close",9:"mmap",10:"mprotect",
              39:"getpid",57:"fork",59:"execve",60:"exit",62:"kill",
              87:"unlink",101:"ptrace",102:"getuid",157:"prctl",
              231:"exit_group",257:"openat"}
    aarch64 = {63:"read",64:"write",93:"exit",94:"exit_group",117:"ptrace",
               167:"prctl",172:"getpid",174:"getuid",178:"gettid",
               215:"munmap",222:"mmap",226:"mprotect"}
    data = open(path,"rb").read()
    arch = arch_detect(path).lower()
    table = aarch64 if "aarch64" in arch or "arm" in arch else x86_64
    with open(output,"w") as f:
        encabezado(f, "syscalls", path)
        f.write(f"Arch: {arch}\n")
        f.write(f"Table: {'aarch64' if table is aarch64 else 'x86_64'}\n\n")
        f.write("### SYSCALLS\n\n")
        if table is x86_64:
            for i in range(len(data)-6):
                if data[i:i+2] == b"\x0f\x05":
                    ctx = data[max(0,i-10):i]
                    m = re.search(rb"\xb8(.)", ctx)
                    if m:
                        n = m.group(1)[0]
                        f.write(f"  0x{i:08x}  → syscall {n} ({table.get(n,'?')})\n")
        else:
            for i in range(len(data)-4):
                if data[i:i+4] == b"\x01\x00\x00\xd4":
                    ctx = data[max(0,i-20):i]
                    m = re.search(rb"\x68\x00\x80\xd2(.)", ctx)
                    if m:
                        n = m.group(1)[0]
                        f.write(f"  0x{i:08x}  → svc #{n} ({table.get(n,'?')})\n")
    print(f"{C.GREEN}[+] Syscalls: {output}{C.RESET}")

def full_syscalls(path, output):
    run_syscalls(path, output)

# ---------- [24] diff ----------
def run_diff(path, output):
    second = input(f"{C.CYAN}Path to second binary{C.RESET} {C.WHITE}> {C.RESET}").strip()
    if not os.path.isfile(second):
        print(f"{C.RED}[!] Does not exist: {second}{C.RESET}"); return
    d1 = open(path,"rb").read()
    d2 = open(second,"rb").read()
    with open(output,"w") as f:
        encabezado(f, "diff", path, f"vs {second}")
        f.write(f"File 1: {path} ({len(d1)} bytes)\n")
        f.write(f"File 2: {second} ({len(d2)} bytes)\n\n")
        if d1 == d2:
            f.write("[=] IDENTICAL\n"); return
        f.write("[!] DIFFER\n\n")
        f.write(f"MD5-1: {hashlib.md5(d1).hexdigest()}\n")
        f.write(f"MD5-2: {hashlib.md5(d2).hexdigest()}\n\n")
        f.write("### DIFFERENCES\n\n")
        diffs = 0
        for i in range(max(len(d1), len(d2))):
            b1 = d1[i] if i < len(d1) else None
            b2 = d2[i] if i < len(d2) else None
            if b1 != b2:
                h1 = f"{b1:02x}" if b1 is not None else "--"
                h2 = f"{b2:02x}" if b2 is not None else "--"
                f.write(f"  0x{i:08x}  {h1}  vs  {h2}\n")
                diffs += 1
                if diffs >= 100: break
    print(f"{C.GREEN}[+] Diff: {output}{C.RESET}")

def full_diff(path, output):
    run_diff(path, output)

# ============================================================
# GUIDES
# ============================================================
def guia_objdump():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [01] objdump - Disassembly and structure{C.RESET}{C.CYAN}            ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"""{C.DIM}
     ┌──────────┐      ┌────────────────┐      ┌──────────┐
     │ Binary   │─────▶│    objdump     │─────▶│  .txt    │
     │ ELF/PE   │      │ -d -D -x -s -t │      │  dump    │
     └──────────┘      └────────────────┘      └──────────┘
{C.RESET}""")
    print(f"{C.GREEN}  ▸ FLAGS:{C.RESET}\n")
    print(f"  {C.CYAN}{'-d':<12}{C.RESET} disassemble code")
    print(f"  {C.CYAN}{'-D':<12}{C.RESET} disassemble all")
    print(f"  {C.CYAN}{'-x':<12}{C.RESET} full headers")
    print(f"  {C.CYAN}{'-s':<12}{C.RESET} hex + ascii")
    print(f"  {C.CYAN}{'-t':<12}{C.RESET} symbol table\n")

def guia_strings():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [02] strings - Printable strings{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}•{C.RESET} Extracts ASCII sequences >= N chars")
    print(f"  {C.CYAN}•{C.RESET} Useful for URLs, keys, messages\n")

def guia_ascii():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [03] ascii - Full readable dump{C.RESET}{C.CYAN}               ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}[1]{C.RESET} strings one per line")
    print(f"  {C.CYAN}[2]{C.RESET} continuous block")
    print(f"  {C.CYAN}[3]{C.RESET} respects real newlines and tabs\n")

def guia_entropia():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [04] entropy - Detect encryption{C.RESET}{C.CYAN}                    ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.GREEN}0.0-3.0{C.RESET}  structured data")
    print(f"  {C.YELLOW}3.0-6.0{C.RESET}  machine code")
    print(f"  {C.YELLOW}6.0-7.5{C.RESET}  lightly compressed")
    print(f"  {C.RED}7.5-8.0{C.RESET}  encrypted / packer\n")

def guia_dlp():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [05] dlp - Sensitive data{C.RESET}{C.CYAN}                          ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}•{C.RESET} Masked PAN, emails, URLs")
    print(f"  {C.CYAN}•{C.RESET} JWT, AWS keys, Google API")
    print(f"  {C.CYAN}•{C.RESET} Private PEM, credentials\n")

def guia_forense():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [06] forensics - Hash + Metadata{C.RESET}{C.CYAN}                      ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}•{C.RESET} MD5, SHA1, SHA256, entropy")
    print(f"  {C.CYAN}•{C.RESET} Permissions, mtime, real type\n")

def guia_radare2():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [07] radare2 - Advanced analysis{C.RESET}{C.CYAN}                    ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}•{C.RESET} info, imports, entrypoints, sections")
    print(f"  {C.CYAN}•{C.RESET} strings, functions, disasm main\n")

def guia_decompile():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [08] decompile - C pseudocode{C.RESET}{C.CYAN}                    ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}pdg{C.RESET} → r2ghidra (best)")
    print(f"  {C.CYAN}pdc{C.RESET} → internal")
    print(f"  {C.CYAN}pdf{C.RESET} → asm only\n")

def guia_readelf():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [09] readelf - ELF headers{C.RESET}{C.CYAN}                       ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
    print(f"  {C.CYAN}•{C.RESET} header, sections, symbols, relocs")
    print(f"  {C.CYAN}•{C.RESET} dynamic, notes, version\n")

def guia_nm():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [10] nm - Symbol table{C.RESET}{C.CYAN}                        ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_sections():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [11] sections - Section map{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_imports():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [12] imports - Imported functions{C.RESET}{C.CYAN}                ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_exports():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [13] exports - Exported functions{C.RESET}{C.CYAN}                ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_relocs():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [14] relocs - Relocations{C.RESET}{C.CYAN}                          ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_dynamic():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [15] dynamic - Dynamic info{C.RESET}{C.CYAN}                        ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_notes():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [16] notes - ELF notes{C.RESET}{C.CYAN}                              ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_hexdump():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [17] hexdump - Hexadecimal dump{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_binwalk():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [18] binwalk - Embedded files{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_yara():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [19] yara - Rule-based scanning{C.RESET}{C.CYAN}                     ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_hashes():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [20] hashes - Multi-algorithm{C.RESET}{C.CYAN}                       ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_packer():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [21] packer - Packer detection{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_strings_utf16():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [22] strings_utf16 - UTF-16 strings{C.RESET}{C.CYAN}                 ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_syscalls():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [23] syscalls - Static detection{C.RESET}{C.CYAN}                  ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

def guia_diff():
    print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
    print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  [24] diff - Compare binaries{C.RESET}{C.CYAN}                       ║{C.RESET}")
    print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")

# ============================================================
# REGISTRY
# (guide, run, full, name)
# ============================================================
MODULOS = {
    "1":  (guia_objdump,       run_objdump,       full_objdump,       "objdump"),
    "2":  (guia_strings,       run_strings,       full_strings,       "strings"),
    "3":  (guia_ascii,         run_ascii,         full_ascii,         "ascii"),
    "4":  (guia_entropia,      run_entropia,      full_entropia,      "entropy"),
    "5":  (guia_dlp,           run_dlp,           full_dlp,           "dlp"),
    "6":  (guia_forense,       run_forense,       full_forense,       "forensics"),
    "7":  (guia_radare2,       run_radare2,       full_radare2,       "radare2"),
    "8":  (guia_decompile,     run_decompile,     full_decompile,     "decompile"),
    "9":  (guia_readelf,       run_readelf,       full_readelf,       "readelf"),
    "10": (guia_nm,            run_nm,            full_nm,            "nm"),
    "11": (guia_sections,      run_sections,      full_sections,      "sections"),
    "12": (guia_imports,       run_imports,       full_imports,       "imports"),
    "13": (guia_exports,       run_exports,       full_exports,       "exports"),
    "14": (guia_relocs,        run_relocs,        full_relocs,        "relocs"),
    "15": (guia_dynamic,       run_dynamic,       full_dynamic,       "dynamic"),
    "16": (guia_notes,         run_notes,         full_notes,         "notes"),
    "17": (guia_hexdump,       run_hexdump,       full_hexdump,       "hexdump"),
    "18": (guia_binwalk,       run_binwalk,       full_binwalk,       "binwalk"),
    "19": (guia_yara,          run_yara,          full_yara,          "yara"),
    "20": (guia_hashes,        run_hashes,        full_hashes,        "hashes"),
    "21": (guia_packer,        run_packer,        full_packer,        "packer"),
    "22": (guia_strings_utf16, run_strings_utf16, full_strings_utf16, "strings_utf16"),
    "23": (guia_syscalls,      run_syscalls,      full_syscalls,      "syscalls"),
    "24": (guia_diff,          run_diff,          full_diff,          "diff"),
}

# ============================================================
# MODULE SUBMENU
# ============================================================
def submenu_modulo(nombre, guia_func, run_func, full_func):
    while True:
        print(f"\n{C.CYAN}╔{'═'*64}╗{C.RESET}")
        print(f"{C.CYAN}║{C.BOLD}{C.YELLOW}  Module: {nombre.upper():<54}{C.RESET}{C.CYAN}║{C.RESET}")
        print(f"{C.CYAN}╚{'═'*64}╝{C.RESET}\n")
        print(f"  {C.GREEN}[1]{C.RESET} Run module")
        print(f"  {C.GREEN}[2]{C.RESET} Show guide")
        print(f"  {C.GREEN}[3]{C.RESET} Run FULL (more complete)")
        print(f"  {C.RED}[4]{C.RESET} Back to main menu")
        print(f"  {C.RED}[0]{C.RESET} Exit ELFCrack\n")
        op = input(f"{C.CYAN}{nombre}{C.RESET} {C.WHITE}> {C.RESET}").strip()

        if op == "0":
            print(f"\n{C.CYAN}[*] Exiting…{C.RESET}\n")
            sys.exit(0)
        elif op == "4":
            return
        elif op == "2":
            guia_func(); pausar()
        elif op == "1":
            path = pedir_ruta()
            if not path: pausar(); continue
            print(f"{C.DIM}  → {arch_detect(path)}{C.RESET}")
            output = pedir_salida(path, nombre)
            try:
                run_func(path, output)
            except Exception as e:
                print(f"{C.RED}[!] Error: {e}{C.RESET}")
                import traceback; traceback.print_exc()
            pausar()
        elif op == "3":
            path = pedir_ruta()
            if not path: pausar(); continue
            print(f"{C.DIM}  → {arch_detect(path)}{C.RESET}")
            output = pedir_salida(path, f"{nombre}_full")
            try:
                full_func(path, output)
            except Exception as e:
                print(f"{C.RED}[!] Error: {e}{C.RESET}")
                import traceback; traceback.print_exc()
            pausar()
        else:
            print(f"{C.RED}[!] Invalid option{C.RESET}")
            pausar()

# ============================================================
# MAIN MENU
# ============================================================
def menu_principal():
    print(f"{C.BOLD}{C.WHITE}  Available modules:{C.RESET}\n")
    print(f"  {C.GREEN}[01]{C.RESET} objdump      {C.GREEN}[02]{C.RESET} strings      {C.GREEN}[03]{C.RESET} ascii")
    print(f"  {C.GREEN}[04]{C.RESET} entropy      {C.GREEN}[05]{C.RESET} dlp          {C.GREEN}[06]{C.RESET} forensics")
    print(f"  {C.GREEN}[07]{C.RESET} radare2      {C.GREEN}[08]{C.RESET} decompile    {C.GREEN}[09]{C.RESET} readelf")
    print(f"  {C.GREEN}[10]{C.RESET} nm           {C.GREEN}[11]{C.RESET} sections     {C.GREEN}[12]{C.RESET} imports")
    print(f"  {C.GREEN}[13]{C.RESET} exports      {C.GREEN}[14]{C.RESET} relocs       {C.GREEN}[15]{C.RESET} dynamic")
    print(f"  {C.GREEN}[16]{C.RESET} notes        {C.GREEN}[17]{C.RESET} hexdump      {C.GREEN}[18]{C.RESET} binwalk")
    print(f"  {C.GREEN}[19]{C.RESET} yara         {C.GREEN}[20]{C.RESET} hashes       {C.GREEN}[21]{C.RESET} packer")
    print(f"  {C.GREEN}[22]{C.RESET} strings_utf16 {C.GREEN}[23]{C.RESET} syscalls    {C.GREEN}[24]{C.RESET} diff")
    print(f"  {C.RED}[0]{C.RESET}  Exit\n")
    return input(f"{C.CYAN}elfcrack{C.RESET} {C.WHITE}> {C.RESET}").strip()

# ============================================================
# MAIN
# ============================================================
def main():
    while True:
        banner()
        op = menu_principal()

        if op == "0":
            print(f"\n{C.CYAN}[*] Exiting…{C.RESET}\n")
            sys.exit(0)

        op_norm = op.lstrip("0") or "0"

        if op_norm not in MODULOS:
            print(f"{C.RED}[!] Invalid option: {op}{C.RESET}")
            pausar()
            continue

        guia_func, run_func, full_func, nombre = MODULOS[op_norm]
        guia_func()
        submenu_modulo(nombre, guia_func, run_func, full_func)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{C.RED}[!] Interrupted{C.RESET}\n")
        sys.exit(0)
