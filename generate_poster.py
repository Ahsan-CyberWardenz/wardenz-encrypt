#!/usr/bin/env python3
"""
CyberWardenZ Poster Generator
Generates a professional poster image for the project
"""

import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("[*] Installing Pillow...")
    os.system(f"{sys.executable} -m pip install Pillow")
    from PIL import Image, ImageDraw, ImageFont

try:
    from colorama import Fore
    print(f"{Fore.GREEN}[+] Generating CyberWardenZ Poster...{Fore.RESET}")
except:
    print("[+] Generating CyberWardenZ Poster...")

WIDTH, HEIGHT = 1200, 1600
img = Image.new('RGB', (WIDTH, HEIGHT), '#0a0a0a')
draw = ImageDraw.Draw(img)

try:
    font_title = ImageFont.truetype("consola.ttf", 42)
    font_sub = ImageFont.truetype("consola.ttf", 24)
    font_body = ImageFont.truetype("consola.ttf", 18)
    font_small = ImageFont.truetype("consola.ttf", 14)
    font_big = ImageFont.truetype("consola.ttf", 28)
except:
    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 42)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 24)
        font_body = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 18)
        font_small = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 14)
        font_big = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 28)
    except:
        font_title = ImageFont.load_default()
        font_sub = font_body = font_small = font_big = ImageFont.load_default()

NEON_GREEN = '#00ff41'
NEON_CYAN = '#00ffff'
NEON_RED = '#ff0040'
NEON_YELLOW = '#ffff00'
NEON_MAGENTA = '#ff00ff'
NEON_BLUE = '#0080ff'
DARK_BG = '#0a0a0a'
CARD_BG = '#111111'
BORDER = '#00ff41'

for i in range(HEIGHT):
    alpha = int(40 * (i / HEIGHT))
    color = (alpha // 4, alpha, alpha // 4)
    draw.line([(0, i), (WIDTH, i)], fill=color)

draw.rectangle([15, 15, WIDTH-16, HEIGHT-16], outline=NEON_GREEN, width=3)
draw.rectangle([20, 20, WIDTH-21, HEIGHT-21], outline=NEON_GREEN, width=1)

draw.rectangle([30, 30, WIDTH-31, 120], outline=NEON_CYAN, width=2, fill='#0d0d0d')
draw.text((WIDTH//2 - 200, 35), "[ CYBERSECURITY PROJECT ]", fill=NEON_CYAN, font=font_sub)
draw.text((WIDTH//2 - 100, 70), "VERSION 2.0", fill=NEON_GREEN, font=font_small)

draw.rectangle([30, 130, WIDTH-31, 132], fill=NEON_GREEN)

draw.text((150, 150), " ██████╗██╗   ██╗██████╗ ███████╗██████╗", fill=NEON_GREEN, font=font_body)
draw.text((150, 175), "██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗", fill=NEON_GREEN, font=font_body)
draw.text((150, 200), "██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝", fill=NEON_GREEN, font=font_body)
draw.text((150, 225), "██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗", fill=NEON_GREEN, font=font_body)
draw.text((150, 250), "╚██████╗   ██║   ██████╔╝███████╗██║  ██║", fill=NEON_GREEN, font=font_body)
draw.text((150, 275), " ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝", fill=NEON_GREEN, font=font_body)

draw.text((200, 310), "W A R D E N Z", fill=NEON_CYAN, font=font_title)

draw.text((250, 365), "Advanced Encryption & Decryption Suite", fill='#aaaaaa', font=font_sub)
draw.text((330, 395), "For Cybersecurity Professionals", fill='#666666', font=font_small)

draw.rectangle([30, 425, WIDTH-31, 427], fill=NEON_GREEN)

draw.rectangle([30, 440, WIDTH-31, 470], fill='#0d0d0d', outline=NEON_CYAN, width=1)
draw.text((200, 445), "[ SYMMETRIC ENCRYPTION ]", fill=NEON_CYAN, font=font_big)

features_sym = [
    ("AES-256-CBC", "Military-grade block cipher with PKCS7 padding", NEON_GREEN),
    ("AES-256-GCM", "Authenticated encryption (confidentiality + integrity)", NEON_GREEN),
    ("ChaCha20-Poly1305", "Modern stream cipher - Google's TLS standard", NEON_GREEN),
    ("Triple DES (3DES)", "Legacy 168-bit key symmetric encryption", NEON_GREEN),
    ("Blowfish", "Classic 64-bit block cipher (AES-backed)", NEON_GREEN),
]

y = 480
for name, desc, color in features_sym:
    draw.text((60, y), "►", fill=color, font=font_body)
    draw.text((85, y), name, fill=NEON_YELLOW, font=font_body)
    draw.text((320, y+2), desc, fill='#888888', font=font_small)
    y += 30

draw.rectangle([30, y+5, WIDTH-31, y+7], fill='#333333')

y += 15
draw.rectangle([30, y, WIDTH-31, y+30], fill='#0d0d0d', outline=NEON_CYAN, width=1)
draw.text((180, y+3), "[ ASYMMETRIC ENCRYPTION ]", fill=NEON_CYAN, font=font_big)
y += 40

features_asym = [
    ("RSA-2048", "Key pair generation with PKCS8/PKCS1 formats", NEON_BLUE),
    ("RSA Encrypt/Decrypt", "OAEP padding for secure text encryption", NEON_BLUE),
    ("RSA Digital Signature", "PSS-based signing & verification", NEON_BLUE),
    ("Ed25519", "Elliptic curve signing (fast + secure)", NEON_BLUE),
]

for name, desc, color in features_asym:
    draw.text((60, y), "►", fill=color, font=font_body)
    draw.text((85, y), name, fill=NEON_YELLOW, font=font_body)
    draw.text((320, y+2), desc, fill='#888888', font=font_small)
    y += 30

draw.rectangle([30, y+5, WIDTH-31, y+7], fill='#333333')

y += 15
draw.rectangle([30, y, WIDTH-31, y+30], fill='#0d0d0d', outline=NEON_CYAN, width=1)
draw.text((210, y+3), "[ HASHING & INTEGRITY ]", fill=NEON_CYAN, font=font_big)
y += 40

features_hash = [
    ("Multi-Algorithm Hash", "MD5 | SHA-1 | SHA-256 | SHA-512 | SHA3 | BLAKE2", NEON_MAGENTA),
    ("HMAC", "HMAC-MD5/SHA1/SHA256/SHA512 authentication", NEON_MAGENTA),
    ("File Integrity", "SHA-256 checksum verification for any file", NEON_MAGENTA),
]

for name, desc, color in features_hash:
    draw.text((60, y), "►", fill=color, font=font_body)
    draw.text((85, y), name, fill=NEON_YELLOW, font=font_body)
    draw.text((320, y+2), desc, fill='#888888', font=font_small)
    y += 30

draw.rectangle([30, y+5, WIDTH-31, y+7], fill='#333333')

y += 15
draw.rectangle([30, y, WIDTH-31, y+30], fill='#0d0d0d', outline=NEON_CYAN, width=1)
draw.text((195, y+3), "[ PASSWORD & KEY TOOLS ]", fill=NEON_CYAN, font=font_big)
y += 40

features_pass = [
    ("Secure Generator", "Cryptographically secure random passwords", NEON_RED),
    ("Strength Analyzer", "Entropy calculation + weakness detection", NEON_RED),
    ("Key Derivation", "PBKDF2 (480K iter) & Scrypt functions", NEON_RED),
]

for name, desc, color in features_pass:
    draw.text((60, y), "►", fill=color, font=font_body)
    draw.text((85, y), name, fill=NEON_YELLOW, font=font_body)
    draw.text((320, y+2), desc, fill='#888888', font=font_small)
    y += 30

draw.rectangle([30, y+5, WIDTH-31, y+7], fill='#333333')

y += 15
draw.rectangle([30, y, WIDTH-31, y+30], fill='#0d0d0d', outline=NEON_CYAN, width=1)
draw.text((210, y+3), "[ ENCODE & UTILITY ]", fill=NEON_CYAN, font=font_big)
y += 40

features_util = [
    ("Base64 / Base32 / Hex / URL", "Complete encoding & decoding toolkit", NEON_GREEN),
    ("XOR Cipher", "Custom key bitwise XOR encryption", NEON_GREEN),
    ("Caesar / ROT13", "Classical cipher algorithms", NEON_GREEN),
    ("Password Vault", "AES-GCM encrypted JSON credential manager", NEON_GREEN),
]

for name, desc, color in features_util:
    draw.text((60, y), "►", fill=color, font=font_body)
    draw.text((85, y), name, fill=NEON_YELLOW, font=font_body)
    draw.text((380, y+2), desc, fill='#888888', font=font_small)
    y += 30

y += 20
draw.rectangle([30, y, WIDTH-31, y+2], fill=NEON_GREEN)

y += 15
draw.rectangle([30, y, WIDTH-31, y+120], fill='#0d0d0d', outline=NEON_GREEN, width=2)

draw.text((60, y+10), "TECH STACK:", fill=NEON_CYAN, font=font_big)
draw.text((60, y+45), "Python 3.8+  |  cryptography lib  |  AES-GCM  |  RSA-2048  |  Ed25519", fill='#aaaaaa', font=font_small)
draw.text((60, y+65), "PBKDF2  |  Scrypt  |  ChaCha20  |  SHA3  |  BLAKE2  |  Pillow", fill='#aaaaaa', font=font_small)
draw.text((60, y+90), "LICENSE: MIT   |   PLATFORM: Windows / Linux / macOS", fill='#888888', font=font_small)

y += 135
draw.rectangle([30, y, WIDTH-31, y+2], fill=NEON_GREEN)

y += 15
draw.text((WIDTH//2 - 250, y), "██  STAY SECURE. STAY VIGILANT.  ██", fill=NEON_RED, font=font_sub)

y += 45
draw.text((WIDTH//2 - 180, y), "github.com/yourusername/cyberwardenz", fill='#555555', font=font_small)

for x in range(25, WIDTH-25, 40):
    draw.rectangle([x, 128, x+2, 132], fill=NEON_GREEN)
    draw.rectangle([x, HEIGHT-32, x+2, HEIGHT-28], fill=NEON_GREEN)

for yy in range(128, HEIGHT-28, 40):
    draw.rectangle([28, yy, 32, yy+2], fill=NEON_GREEN)
    draw.rectangle([WIDTH-32, yy, WIDTH-28, yy+2], fill=NEON_GREEN)

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CyberWardenZ_Poster.png")
img.save(output_path, "PNG", quality=95)
print(f"[+] Poster saved to: {output_path}")
print(f"[+] Size: {WIDTH}x{HEIGHT} pixels")

try:
    from colorama import Fore, Style
    print(f"\n{Fore.GREEN}{Style.BRIGHT}  ╔═══════════════════════════════════════╗")
    print(f"  ║   CyberWardenZ Poster Generated!     ║")
    print(f"  ║   File: CyberWardenZ_Poster.png      ║")
    print(f"  ║   Size: {WIDTH}x{HEIGHT} pixels           ║")
    print(f"  ╚═══════════════════════════════════════╝{Style.RESET}")
except:
    print("\n  CyberWardenZ Poster Generated Successfully!")
    print(f"  Open CyberWardenZ_Poster.png to view.")
