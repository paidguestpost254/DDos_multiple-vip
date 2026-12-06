import os
import sys
import time

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"

VIP_BANNER = r"""
 _   _ _   _ ____ ____    _    ___ _   _ _____   __   __ ___ ____  
| | | | | | / ___/ ___|  / \  |_ _| \ | | ____|  \ \ / /|_ _|  _ \ 
| |_| | | | \___ \___ \ / _ \  | ||  \| |  _|     \ V /  | || |_) |
|  _  | |_| |___) |__) / ___ \ | || |\  | |___     | |   | ||  __/ 
|_| |_|\___/|____/____/_/   \_\___|_| \_|_____|    |_|  |___|_|    
"""

SUBTITLE = "        >> H U S S A I N E   V I P   D D O S   E N G I N E <<"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def gradient_text(text, start=(255, 20, 147), end=(0, 200, 255)):
    """Render text with an RGB gradient."""
    lines = text.split("\n")
    total = sum(len(l) for l in lines) or 1
    idx = 0
    out = []
    for line in lines:
        buf = ""
        for ch in line:
            t = idx / total
            r = int(start[0] + (end[0] - start[0]) * t)
            g = int(start[1] + (end[1] - start[1]) * t)
            b = int(start[2] + (end[2] - start[2]) * t)
            buf += f"\033[38;2;{r};{g};{b}m{ch}"
            idx += 1
        out.append(buf + RESET)
    return "\n".join(out)


def typing_print(text, delay=0.002, color=CYAN):
    for ch in text:
        sys.stdout.write(color + ch + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def show_banner():
    clear()
    print(gradient_text(VIP_BANNER))
    print(gradient_text(SUBTITLE, (0, 220, 120), (255, 180, 0)))
    print(f"{BOLD}{MAGENTA}    ══════════════════════════════════════════════════════════{RESET}")
    print(f"{YELLOW}    [ Author ] {WHITE}: Hussaine")
    print(f"{YELLOW}    [ Version] {WHITE}: 2.0-VIP")
    print(f"{YELLOW}    [ Engine ] {WHITE}: UDP · SYN · HTTP  (multi-threaded)")
    print(f"{MAGENTA}    ══════════════════════════════════════════════════════════{RESET}\n")


def menu():
    print(f"{BOLD}{CYAN}  ┌───────────────── ATTACK VECTORS ─────────────────┐{RESET}")
    print(f"{CYAN}  │{RESET}  {GREEN}[1]{RESET} UDP Flood       {WHITE}(bandwidth / port saturation){RESET}")
    print(f"{CYAN}  │{RESET}  {GREEN}[2]{RESET} TCP SYN Flood   {WHITE}(connection-table exhaustion){RESET}")
    print(f"{CYAN}  │{RESET}  {GREEN}[3]{RESET} HTTP Flood      {WHITE}(L7 request flooding){RESET}")
    print(f"{CYAN}  │{RESET}  {GREEN}[4]{RESET} Multi-Vector    {WHITE}(all engines at once){RESET}")
    print(f"{CYAN}  │{RESET}  {GREEN}[0]{RESET} Exit")
    print(f"{CYAN}  └──────────────────────────────────────────────────┘{RESET}\n")


def ask(prompt, cast=str, default=None):
    raw = input(f"{BOLD}{YELLOW}  ➜ {prompt}: {RESET}").strip()
    if not raw and default is not None:
        return default
    try:
        return cast(raw)
    except ValueError:
        return default


def confirm(msg):
    ans = input(f"{BOLD}{YELLOW}  ? {msg} [y/N]: {RESET}").strip().lower()
    return ans in ("y", "yes")
