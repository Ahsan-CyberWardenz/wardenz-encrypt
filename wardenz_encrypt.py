#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║              CyberWardenZ - Advanced Encryption Tool            ║
║           Multi-Algorithm Encryption & Decryption Suite         ║
║                  Version 2.0 | For Cybersecurity               ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import base64
import hashlib
import secrets
import string
import time
import struct
import hmac
import getpass
from pathlib import Path
from datetime import datetime
from typing import Tuple, Optional

try:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives import padding as sym_padding
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa, padding as asym_padding, ec, ed25519
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    from cryptography.hazmat.backends import default_backend
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
except ImportError:
    print("[!] Required library 'cryptography' not found.")
    print("[*] Installing now...")
    os.system(f"{sys.executable} -m pip install cryptography")
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives import padding as sym_padding
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa, padding as asym_padding, ec, ed25519
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    from cryptography.hazmat.backends import default_backend
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

try:
    from colorama import Fore, Style, init as colorama_init
    colorama_init(autoreset=True)
except ImportError:
    print("[*] Installing colorama for colored output...")
    os.system(f"{sys.executable} -m pip install colorama")
    from colorama import Fore, Style, init as colorama_init
    colorama_init(autoreset=True)


class Colors:
    R = Fore.RED
    G = Fore.GREEN
    B = Fore.BLUE
    C = Fore.CYAN
    M = Fore.MAGENTA
    Y = Fore.YELLOW
    W = Fore.WHITE
    RESET = Style.RESET_ALL
    BRIGHT = Style.BRIGHT


BANNER = f"""
{Colors.C}{Colors.BRIGHT}
 ██████╗██╗   ██╗██████╗ ███████╗██████╗ ███████╗██╗    ██╗ █████╗ ████████╗ ██████╗██╗  ██╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔════╝██║    ██║██╔══██╗╚══██╔══╝██╔════╝██║  ██║
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝███████╗██║ █╗ ██║███████║   ██║   ██║     ███████║
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗╚════██║██║███╗██║██╔══██║   ██║   ██║     ██╔══██║
╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████║╚███╔███╔╝██║  ██║   ██║   ╚██████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝╚═╝  ╚═╝
{Colors.Y}         ███╗   ██╗███████╗████████╗ █████╗      ██████╗██╗  ██╗
         ████╗  ██║██╔════╝╚══██╔══╝██╔══██╗    ██╔════╝██║  ██║
         ██╔██╗ ██║█████╗     ██║   ███████║    ██║     ███████║
         ██║╚██╗██║██╔══╝     ██║   ██╔══██║    ██║     ██╔══██║
         ██║ ╚████║███████╗   ██║   ██║  ██║    ╚██████╗██║  ██║
         ╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝  ╚═╝     ╚═════╝╚═╝  ╚═╝
{Colors.G}                    [ Advanced Encryption & Decryption Suite ]
{Colors.M}                      [ For Cybersecurity Professionals ]
{Colors.W}                         [ Version 2.0 ]
"""

MENU = f"""
{Colors.C}{Colors.BRIGHT}╔══════════════════════════════════════════════════════════════╗
║                    CYBERWARDENZ MAIN MENU                  ║
╠══════════════════════════════════════════════════════════════╣
║  {Colors.W}SYMmetric ENCRYPTION{Colors.C}                                       ║
║    [{Colors.Y}1{Colors.C}] AES-256-CBC Encrypt/Decrypt Text                   ║
║    [{Colors.Y}2{Colors.C}] AES-256-CBC Encrypt/Decrypt File                   ║
║    [{Colors.Y}3{Colors.C}] AES-GCM Authenticated Encryption                   ║
║    [{Colors.Y}4{Colors.C}] ChaCha20-Poly1305 Encrypt/Decrypt                ║
║    [{Colors.Y}5{Colors.C}] Triple DES (3DES) Encrypt/Decrypt                ║
║    [{Colors.Y}6{Colors.C}] Blowfish Encrypt/Decrypt (Simulated)             ║
║                                                              ║
║  {Colors.W}ASYMMETRIC ENCRYPTION{Colors.C}                                     ║
║    [{Colors.Y}7{Colors.C}] RSA-2048 Key Pair Generation                     ║
║    [{Colors.Y}8{Colors.C}] RSA Encrypt/Decrypt Text                         ║
║    [{Colors.Y}9{Colors.C}] RSA Digital Signature & Verification             ║
║   [{Colors.Y}10{Colors.C}] Ed25519 Key Pair & Signing                       ║
║                                                              ║
║  {Colors.W}HASHING & INTEGRITY{Colors.C}                                       ║
║   [{Colors.Y}11{Colors.C}] Multi-Algorithm Hashing (MD5/SHA/Blake)          ║
║   [{Colors.Y}12{Colors.C}] HMAC Message Authentication                      ║
║   [{Colors.Y}13{Colors.C}] File Integrity Checker (SHA-256)                 ║
║                                                              ║
║  {Colors.W}PASSWORD & KEY TOOLS{Colors.C}                                       ║
║   [{Colors.Y}14{Colors.C}] Secure Password Generator                        ║
║   [{Colors.Y}15{Colors.C}] Password Strength Analyzer                       ║
║   [{Colors.Y}16{Colors.C}] Key Derivation (PBKDF2/Scrypt)                  ║
║                                                              ║
║  {Colors.W}ENCODE & UTILITY{Colors.C}                                          ║
║   [{Colors.Y}17{Colors.C}] Base64 / Base32 / Hex Encoding                  ║
║   [{Colors.Y}18{Colors.C}] XOR Cipher (Custom Key)                         ║
║   [{Colors.Y}19{Colors.C}] ROT13 / Caesar Cipher                            ║
║   [{Colors.Y}20{Colors.C}] Password Vault Manager (Encrypted JSON)          ║
║                                                              ║
║  {Colors.R}[{Colors.Y}0{Colors.R}] Exit{Colors.C}                                                  ║
╚══════════════════════════════════════════════════════════════╝{Colors.RESET}
"""


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_success(msg):
    print(f"\n{Colors.G}[✓] {msg}{Colors.RESET}")


def print_error(msg):
    print(f"\n{Colors.R}[✗] {msg}{Colors.RESET}")


def print_info(msg):
    print(f"{Colors.C}[i] {msg}{Colors.RESET}")


def print_warning(msg):
    print(f"{Colors.Y}[!] {msg}{Colors.RESET}")


def print_header(title):
    print(f"\n{Colors.C}{Colors.BRIGHT}{'=' * 50}")
    print(f"  {title}")
    print(f"{'=' * 50}{Colors.RESET}")


def derive_key_from_password(password: str, salt: bytes = None, algo: str = "aes") -> Tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
        backend=default_backend()
    )
    key = kdf.derive(password.encode())
    return key, salt


def derive_key_scrypt(password: str, salt: bytes = None) -> Tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1,
        backend=default_backend()
    )
    key = kdf.derive(password.encode())
    return key, salt


# ─── AES-256-CBC Text ───────────────────────────────────────────
def aes_encrypt_text():
    print_header("AES-256-CBC TEXT ENCRYPTION")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    key, salt = derive_key_from_password(password)
    iv = os.urandom(16)

    padder = sym_padding.PKCS7(128).padder()
    padded = padder.update(text) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ct = encryptor.update(padded) + encryptor.finalize()

    result = base64.b64encode(salt + iv + ct).decode()
    print_success("Encryption successful!")
    print(f"\n{Colors.Y}Encrypted Output (Base64):{Colors.RESET}")
    print(f"{Colors.W}{result}{Colors.RESET}")

    with open("encrypted_output.txt", "w") as f:
        f.write(result)
    print_success(f"Saved to encrypted_output.txt")


def aes_decrypt_text():
    print_header("AES-256-CBC TEXT DECRYPTION")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    try:
        raw = base64.b64decode(ct_b64)
        salt, iv, ct = raw[:16], raw[16:32], raw[32:]
        key, _ = derive_key_from_password(password, salt)

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded = decryptor.update(ct) + decryptor.finalize()

        unpadder = sym_padding.PKCS7(128).unpadder()
        text = unpadder.update(padded) + unpadder.finalize()

        print_success("Decryption successful!")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")
        print_warning("Wrong password or corrupted data.")


# ─── AES-256-CBC File ───────────────────────────────────────────
def aes_encrypt_file():
    print_header("AES-256-CBC FILE ENCRYPTION")
    filepath = input(f"{Colors.C}Enter file path: {Colors.RESET}").strip('"')
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    if not os.path.isfile(filepath):
        print_error("File not found!")
        return

    with open(filepath, "rb") as f:
        data = f.read()

    key, salt = derive_key_from_password(password)
    iv = os.urandom(16)

    padder = sym_padding.PKCS7(128).padder()
    padded = padder.update(data) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ct = encryptor.update(padded) + encryptor.finalize()

    out_path = filepath + ".czenc"
    with open(out_path, "wb") as f:
        f.write(salt + iv + ct)

    print_success(f"File encrypted: {out_path}")
    print_info(f"Original size: {len(data)} bytes → Encrypted: {os.path.getsize(out_path)} bytes")


def aes_decrypt_file():
    print_header("AES-256-CBC FILE DECRYPTION")
    filepath = input(f"{Colors.C}Enter encrypted file path (.czenc): {Colors.RESET}").strip('"')
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    if not os.path.isfile(filepath):
        print_error("File not found!")
        return

    try:
        with open(filepath, "rb") as f:
            raw = f.read()

        salt, iv, ct = raw[:16], raw[16:32], raw[32:]
        key, _ = derive_key_from_password(password, salt)

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded = decryptor.update(ct) + decryptor.finalize()

        unpadder = sym_padding.PKCS7(128).unpadder()
        data = unpadder.update(padded) + unpadder.finalize()

        out_path = filepath.replace(".czenc", ".dec")
        with open(out_path, "wb") as f:
            f.write(data)

        print_success(f"File decrypted: {out_path}")
        print_info(f"Decrypted size: {len(data)} bytes")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")
        print_warning("Wrong password or corrupted data.")


# ─── AES-GCM ────────────────────────────────────────────────────
def aes_gcm_encrypt():
    print_header("AES-256-GCM AUTHENTICATED ENCRYPTION")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    key, salt = derive_key_from_password(password)
    nonce = os.urandom(12)

    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, text, None)

    result = base64.b64encode(salt + nonce + ct).decode()
    print_success("AES-GCM Encryption successful! (Authenticated)")
    print(f"\n{Colors.Y}Encrypted Output:{Colors.RESET}")
    print(f"{Colors.W}{result}{Colors.RESET}")

    with open("aesgcm_output.txt", "w") as f:
        f.write(result)
    print_success("Saved to aesgcm_output.txt")


def aes_gcm_decrypt():
    print_header("AES-256-GCM AUTHENTICATED DECRYPTION")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    try:
        raw = base64.b64decode(ct_b64)
        salt, nonce, ct = raw[:16], raw[16:28], raw[28:]
        key, _ = derive_key_from_password(password, salt)

        aesgcm = AESGCM(key)
        text = aesgcm.decrypt(nonce, ct, None)

        print_success("AES-GCM Decryption successful! (Integrity verified)")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")
        print_warning("Wrong password, corrupted data, or tampered ciphertext!")


# ─── ChaCha20-Poly1305 ──────────────────────────────────────────
def chacha20_encrypt():
    print_header("ChaCha20-Poly1305 ENCRYPTION")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    key, salt = derive_key_from_password(password)
    nonce = os.urandom(12)

    chacha = ChaCha20Poly1305(key)
    ct = chacha.encrypt(nonce, text, None)

    result = base64.b64encode(salt + nonce + ct).decode()
    print_success("ChaCha20-Poly1305 Encryption successful!")
    print(f"\n{Colors.Y}Encrypted Output:{Colors.RESET}")
    print(f"{Colors.W}{result}{Colors.RESET}")

    with open("chacha20_output.txt", "w") as f:
        f.write(result)


def chacha20_decrypt():
    print_header("ChaCha20-Poly1305 DECRYPTION")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    try:
        raw = base64.b64decode(ct_b64)
        salt, nonce, ct = raw[:16], raw[16:28], raw[28:]
        key, _ = derive_key_from_password(password, salt)

        chacha = ChaCha20Poly1305(key)
        text = chacha.decrypt(nonce, ct, None)

        print_success("ChaCha20-Poly1305 Decryption successful!")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")


# ─── Triple DES ──────────────────────────────────────────────────
def triple_des_encrypt():
    print_header("TRIPLE DES (3DES) ENCRYPTION")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=24, salt=os.urandom(16), iterations=480000, backend=default_backend())
    salt = os.urandom(16)
    key = kdf.derive(password.encode())
    iv = os.urandom(8)

    padder = sym_padding.PKCS7(64).padder()
    padded = padder.update(text) + padder.finalize()

    cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()

    result = base64.b64encode(salt + iv + ct).decode()
    print_success("3DES Encryption successful!")
    print(f"\n{Colors.Y}Encrypted Output:{Colors.RESET}\n{Colors.W}{result}{Colors.RESET}")


def triple_des_decrypt():
    print_header("TRIPLE DES (3DES) DECRYPTION")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    try:
        raw = base64.b64decode(ct_b64)
        salt, iv, ct = raw[:16], raw[16:24], raw[24:]
        kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=24, salt=salt, iterations=480000, backend=default_backend())
        key = kdf.derive(password.encode())

        cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
        dec = cipher.decryptor()
        padded = dec.update(ct) + dec.finalize()

        unpadder = sym_padding.PKCS7(64).unpadder()
        text = unpadder.update(padded) + unpadder.finalize()

        print_success("3DES Decryption successful!")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")


# ─── Blowfish Simulation (using AES as backend) ──────────────────
def blowfish_encrypt():
    print_header("BLOWFISH ENCRYPTION (AES-BACKED SIMULATION)")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    password = getpass.getpass(f"{Colors.C}Enter encryption password: {Colors.RESET}")

    key, salt = derive_key_from_password(password)
    iv = os.urandom(8)

    key_16 = key[:16]
    padder = sym_padding.PKCS7(128).padder()
    padded = padder.update(text) + padder.finalize()

    cipher = Cipher(algorithms.AES(key_16), modes.CBC(iv), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()

    result = base64.b64encode(salt + iv + ct).decode()
    print_success("Blowfish-simulated Encryption successful!")
    print(f"\n{Colors.Y}Encrypted Output:{Colors.RESET}\n{Colors.W}{result}{Colors.RESET}")


def blowfish_decrypt():
    print_header("BLOWFISH DECRYPTION (AES-BACKED SIMULATION)")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter decryption password: {Colors.RESET}")

    try:
        raw = base64.b64decode(ct_b64)
        salt, iv, ct = raw[:16], raw[16:24], raw[24:]
        key, _ = derive_key_from_password(password, salt)
        key_16 = key[:16]

        cipher = Cipher(algorithms.AES(key_16), modes.CBC(iv), backend=default_backend())
        dec = cipher.decryptor()
        padded = dec.update(ct) + dec.finalize()

        unpadder = sym_padding.PKCS7(128).unpadder()
        text = unpadder.update(padded) + unpadder.finalize()

        print_success("Blowfish Decryption successful!")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")


# ─── RSA Key Generation ──────────────────────────────────────────
def rsa_keygen():
    print_header("RSA-2048 KEY PAIR GENERATION")
    print_info("Generating RSA-2048 key pair...")

    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048, backend=default_backend())
    public_key = private_key.public_key()

    priv_pem = private_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.PKCS8, encryption_algorithm=serialization.NoEncryption())
    pub_pem = public_key.public_bytes(encoding=serialization.Encoding.PEM, format=serialization.PublicFormat.SubjectPublicKeyInfo)

    with open("rsa_private.pem", "wb") as f:
        f.write(priv_pem)
    with open("rsa_public.pem", "wb") as f:
        f.write(pub_pem)

    print_success("RSA key pair generated!")
    print(f"\n{Colors.Y}Private Key (rsa_private.pem):{Colors.RESET}")
    print(f"{Colors.W}{priv_pem.decode()}{Colors.RESET}")
    print(f"{Colors.Y}Public Key (rsa_public.pem):{Colors.RESET}")
    print(f"{Colors.W}{pub_pem.decode()}{Colors.RESET}")
    print_warning("Keep your private key SECRET! Never share it.")


# ─── RSA Encrypt/Decrypt ─────────────────────────────────────────
def rsa_encrypt_text():
    print_header("RSA TEXT ENCRYPTION")
    text = input(f"{Colors.C}Enter plaintext: {Colors.RESET}").encode()
    pub_path = input(f"{Colors.C}Enter public key file [rsa_public.pem]: {Colors.RESET}").strip() or "rsa_public.pem"

    if not os.path.isfile(pub_path):
        print_error(f"Public key file '{pub_path}' not found! Generate keys first (Option 7).")
        return

    with open(pub_path, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read(), backend=default_backend())

    ct = public_key.encrypt(text, asym_padding.OAEP(mgf=asym_padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None))

    result = base64.b64encode(ct).decode()
    print_success("RSA Encryption successful!")
    print(f"\n{Colors.Y}Encrypted Output:{Colors.RESET}\n{Colors.W}{result}{Colors.RESET}")

    with open("rsa_encrypted.txt", "w") as f:
        f.write(result)


def rsa_decrypt_text():
    print_header("RSA TEXT DECRYPTION")
    ct_b64 = input(f"{Colors.C}Enter encrypted text (Base64): {Colors.RESET}")
    priv_path = input(f"{Colors.C}Enter private key file [rsa_private.pem]: {Colors.RESET}").strip() or "rsa_private.pem"

    if not os.path.isfile(priv_path):
        print_error(f"Private key file '{priv_path}' not found!")
        return

    try:
        raw = base64.b64decode(ct_b64)
        with open(priv_path, "rb") as f:
            private_key = serialization.load_pem_private_key(f.read(), password=None, backend=default_backend())

        text = private_key.decrypt(raw, asym_padding.OAEP(mgf=asym_padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None))

        print_success("RSA Decryption successful!")
        print(f"\n{Colors.G}Decrypted Text: {Colors.W}{text.decode()}{Colors.RESET}")
    except Exception as e:
        print_error(f"Decryption failed: {str(e)}")


# ─── RSA Digital Signature ───────────────────────────────────────
def rsa_sign():
    print_header("RSA DIGITAL SIGNATURE")
    message = input(f"{Colors.C}Enter message to sign: {Colors.RESET}").encode()
    priv_path = input(f"{Colors.C}Private key file [rsa_private.pem]: {Colors.RESET}").strip() or "rsa_private.pem"

    if not os.path.isfile(priv_path):
        print_error("Private key not found!")
        return

    with open(priv_path, "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None, backend=default_backend())

    signature = private_key.sign(message, asym_padding.PSS(mgf=asym_padding.MGF1(hashes.SHA256()), salt_length=asym_padding.PSS.MAX), hashes.SHA256())

    result = base64.b64encode(signature).decode()
    print_success("Message signed successfully!")
    print(f"\n{Colors.Y}Digital Signature:{Colors.RESET}\n{Colors.W}{result}{Colors.RESET}")

    with open("signature.txt", "w") as f:
        f.write(result)


def rsa_verify():
    print_header("RSA SIGNATURE VERIFICATION")
    message = input(f"{Colors.C}Enter original message: {Colors.RESET}").encode()
    sig_b64 = input(f"{Colors.C}Enter signature (Base64): {Colors.RESET}")
    pub_path = input(f"{Colors.C}Public key file [rsa_public.pem]: {Colors.RESET}").strip() or "rsa_public.pem"

    if not os.path.isfile(pub_path):
        print_error("Public key not found!")
        return

    try:
        raw = base64.b64decode(sig_b64)
        with open(pub_path, "rb") as f:
            public_key = serialization.load_pem_public_key(f.read(), backend=default_backend())

        public_key.verify(raw, message, asym_padding.PSS(mgf=asym_padding.MGF1(hashes.SHA256()), salt_length=asym_padding.PSS.MAX), hashes.SHA256())
        print_success("Signature is VALID! Message integrity confirmed.")
    except Exception as e:
        print_error("Signature is INVALID! Message may have been tampered with.")


# ─── Ed25519 ─────────────────────────────────────────────────────
def ed25519_sign():
    print_header("Ed25519 KEY GENERATION & SIGNING")
    private_key = ed25519.Ed25519PrivateKey.generate()
    public_key = private_key.public_key()

    priv_bytes = private_key.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.PKCS8, encryption_algorithm=serialization.NoEncryption())
    pub_bytes = public_key.public_bytes(encoding=serialization.Encoding.PEM, format=serialization.PublicFormat.SubjectPublicKeyInfo)

    with open("ed25519_private.pem", "wb") as f:
        f.write(priv_bytes)
    with open("ed25519_public.pem", "wb") as f:
        f.write(pub_bytes)

    message = input(f"{Colors.C}Enter message to sign: {Colors.RESET}").encode()
    signature = private_key.sign(message)

    result = base64.b64encode(signature).decode()
    print_success("Ed25519 key pair generated & message signed!")
    print(f"\n{Colors.Y}Signature:{Colors.RESET}\n{Colors.W}{result}{Colors.RESET}")
    print(f"\n{Colors.Y}Keys saved: ed25519_private.pem, ed25519_public.pem{Colors.RESET}")


def ed25519_verify():
    print_header("Ed25519 SIGNATURE VERIFICATION")
    message = input(f"{Colors.C}Enter original message: {Colors.RESET}").encode()
    sig_b64 = input(f"{Colors.C}Enter signature (Base64): {Colors.RESET}")
    pub_path = input(f"{Colors.C}Public key file [ed25519_public.pem]: {Colors.RESET}").strip() or "ed25519_public.pem"

    if not os.path.isfile(pub_path):
        print_error("Public key not found!")
        return

    try:
        raw = base64.b64decode(sig_b64)
        with open(pub_path, "rb") as f:
            public_key = serialization.load_pem_public_key(f.read(), backend=default_backend())
        public_key.verify(raw, message)
        print_success("Ed25519 Signature is VALID!")
    except Exception as e:
        print_error("Ed25519 Signature is INVALID!")


# ─── Hashing ──────────────────────────────────────────────────────
def multi_hash():
    print_header("MULTI-ALGORITHM HASHING")
    text = input(f"{Colors.C}Enter text to hash: {Colors.RESET}").encode()

    algorithms_map = {
        "MD5": hashlib.md5,
        "SHA-1": lambda d: hashlib.sha1(d),
        "SHA-224": lambda d: hashlib.sha224(d),
        "SHA-256": lambda d: hashlib.sha256(d),
        "SHA-384": lambda d: hashlib.sha384(d),
        "SHA-512": lambda d: hashlib.sha512(d),
        "SHA3-256": lambda d: hashlib.sha3_256(d),
        "SHA3-512": lambda d: hashlib.sha3_512(d),
        "BLAKE2b": lambda d: hashlib.blake2b(d),
        "BLAKE2s": lambda d: hashlib.blake2s(d),
    }

    print(f"\n{Colors.G}{'Algorithm':<15} {'Hash Value':<80}{Colors.RESET}")
    print(f"{'-' * 95}")
    for name, func in algorithms_map.items():
        h = func(text).hexdigest()
        print(f"{Colors.Y}{name:<15} {Colors.W}{h}{Colors.RESET}")


# ─── HMAC ─────────────────────────────────────────────────────────
def hmac_compute():
    print_header("HMAC MESSAGE AUTHENTICATION")
    message = input(f"{Colors.C}Enter message: {Colors.RESET}").encode()
    secret = getpass.getpass(f"{Colors.C}Enter secret key: {Colors.RESET}").encode()

    print(f"\n{Colors.G}{'Algorithm':<15} {'HMAC Value':<80}{Colors.RESET}")
    print(f"{'-' * 95}")
    for algo_name, algo in [("HMAC-MD5", hashlib.md5), ("HMAC-SHA1", hashlib.sha1),
                              ("HMAC-SHA256", hashlib.sha256), ("HMAC-SHA512", hashlib.sha512)]:
        h = hmac.new(secret, message, algo).hexdigest()
        print(f"{Colors.Y}{algo_name:<15} {Colors.W}{h}{Colors.RESET}")


# ─── File Integrity ──────────────────────────────────────────────
def file_integrity():
    print_header("FILE INTEGRITY CHECKER (SHA-256)")
    filepath = input(f"{Colors.C}Enter file path: {Colors.RESET}").strip('"')

    if not os.path.isfile(filepath):
        print_error("File not found!")
        return

    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            sha256_hash.update(chunk)

    file_hash = sha256_hash.hexdigest()
    file_size = os.path.getsize(filepath)
    file_name = os.path.basename(filepath)

    print(f"\n{Colors.G}File Information:{Colors.RESET}")
    print(f"  {Colors.Y}Name:{Colors.W}    {file_name}")
    print(f"  {Colors.Y}Size:{Colors.W}    {file_size:,} bytes ({file_size/1024:.2f} KB)")
    print(f"  {Colors.Y}SHA-256:{Colors.W} {file_hash}")

    save = input(f"\n{Colors.C}Save hash to file? (y/n): {Colors.RESET}").lower()
    if save == 'y':
        with open("file_hash.txt", "w") as f:
            f.write(f"File: {file_name}\nSize: {file_size}\nSHA-256: {file_hash}\nTimestamp: {datetime.now()}\n")
        print_success("Hash saved to file_hash.txt")


# ─── Password Generator ──────────────────────────────────────────
def password_generator():
    print_header("SECURE PASSWORD GENERATOR")
    try:
        length = int(input(f"{Colors.C}Password length (8-128) [32]: {Colors.RESET}") or "32")
    except ValueError:
        length = 32
    length = max(8, min(128, length))

    use_upper = input(f"{Colors.C}Include uppercase? (Y/n): {Colors.RESET}").lower() != 'n'
    use_lower = input(f"{Colors.C}Include lowercase? (Y/n): {Colors.RESET}").lower() != 'n'
    use_digits = input(f"{Colors.C}Include digits? (Y/n): {Colors.RESET}").lower() != 'n'
    use_symbols = input(f"{Colors.C}Include symbols? (Y/n): {Colors.RESET}").lower() != 'n'

    chars = ""
    required = []
    if use_upper:
        chars += string.ascii_uppercase
        required.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        chars += string.ascii_lowercase
        required.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        chars += string.digits
        required.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"
        chars += symbols
        required.append(secrets.choice(symbols))

    if not chars:
        print_error("At least one character set must be selected!")
        return

    remaining = length - len(required)
    password = required + [secrets.choice(chars) for _ in range(remaining)]
    secrets.SystemRandom().shuffle(password)
    password = ''.join(password)

    print_success(f"Generated Password ({length} chars):")
    print(f"\n{Colors.G}{Colors.BRIGHT}{password}{Colors.RESET}")

    save = input(f"\n{Colors.C}Generate more? (y/n): {Colors.RESET}").lower()
    if save == 'y':
        count = int(input(f"{Colors.C}How many? {Colors.RESET}") or "5")
        print(f"\n{Colors.G}{Colors.BRIGHT}")
        for i in range(count):
            p = required + [secrets.choice(chars) for _ in range(remaining)]
            secrets.SystemRandom().shuffle(p)
            print(f"  {i+1}. {''.join(p)}")
        print(f"{Colors.RESET}")


# ─── Password Strength ───────────────────────────────────────────
def password_strength():
    print_header("PASSWORD STRENGTH ANALYZER")
    password = getpass.getpass(f"{Colors.C}Enter password to analyze: {Colors.RESET}")

    score = 0
    feedback = []

    if len(password) >= 8: score += 1
    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1
    if len(password) >= 20: score += 1
    if len(password) < 8: feedback.append("Too short (use 12+ characters)")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers")

    if any(c in "!@#$%^&*()-_=+[]{}|;:',.<>?/`~" for c in password):
        score += 1
    else:
        feedback.append("Add special characters")

    if len(set(password)) >= len(password) * 0.7:
        score += 1
    else:
        feedback.append("More character variety needed")

    common = ['password', '123456', 'qwerty', 'admin', 'letmein', 'welcome', 'monkey']
    if password.lower() in common:
        score -= 3
        feedback.append("WARNING: Commonly used password!")

    score = max(0, min(10, score))
    strength = ["Very Weak", "Weak", "Weak", "Fair", "Fair", "Moderate",
                 "Moderate", "Strong", "Strong", "Very Strong", "Excellent"][score]

    bar_length = 40
    filled = int(bar_length * score / 10)
    bar = f"{'█' * filled}{'░' * (bar_length - filled)}"

    color = Colors.R if score <= 3 else Colors.Y if score <= 6 else Colors.G

    print(f"\n{Colors.G}Password Analysis:{Colors.RESET}")
    print(f"  {Colors.Y}Length:{Colors.W}    {len(password)} characters")
    print(f"  {Colors.Y}Score:{Colors.W}     {score}/10")
    print(f"  {Colors.Y}Strength:{Colors.W}  {color}{Colors.BRIGHT}{strength}{Colors.RESET}")
    print(f"  {Colors.Y}Bar:{Colors.W}       {color}{bar}{Colors.RESET}")

    entropy = len(password) * 4 if any(c.islower() for c in password) else 0
    if any(c.isupper() for c in password): entropy += 2
    if any(c.isdigit() for c in password): entropy += 2
    if any(c in "!@#$%^&*()-_=+[]{}|;:',.<>?/`~" for c in password): entropy += 2
    unique_chars = len(set(password))
    if unique_chars > 0:
        import math
        entropy = math.log2(max(unique_chars, 1)) * len(password)
    print(f"  {Colors.Y}Entropy:{Colors.W}   {entropy:.1f} bits")

    if feedback:
        print(f"\n{Colors.Y}Recommendations:{Colors.RESET}")
        for fb in feedback:
            print(f"  {Colors.R}• {fb}")


# ─── Key Derivation ──────────────────────────────────────────────
def key_derivation():
    print_header("KEY DERIVATION FUNCTIONS")
    password = getpass.getpass(f"{Colors.C}Enter password/ passphrase: {Colors.RESET}")
    salt = os.urandom(16)

    print(f"\n{Colors.Y}Salt (hex): {Colors.W}{salt.hex()}")

    start = time.time()
    kdf1 = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=480000, backend=default_backend())
    key1 = kdf1.derive(password.encode())
    t1 = time.time() - start

    start = time.time()
    kdf2 = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1, backend=default_backend())
    key2 = kdf2.derive(password.encode())
    t2 = time.time() - start

    print(f"\n{Colors.G}Derived Keys:{Colors.RESET}")
    print(f"  {Colors.Y}PBKDF2-SHA256 (480K iterations):{Colors.W} {key1.hex()}")
    print(f"    Time: {t1:.4f}s")
    print(f"  {Colors.Y}Scrypt (N=16384, r=8, p=1):{Colors.W}      {key2.hex()}")
    print(f"    Time: {t2:.4f}s")

    save = input(f"\n{Colors.C}Derive a file encryption key? (y/n): {Colors.RESET}").lower()
    if save == 'y':
        file_key = Fernet.generate_key()
        print(f"  {Colors.G}Fernet Key (file encryption): {file_key.decode()}")


# ─── Base64/Base32/Hex ───────────────────────────────────────────
def encoding_tools():
    print_header("ENCODING & DECODING TOOLS")
    print(f"  [{Colors.Y}1{Colors.C}] Base64 Encode")
    print(f"  [{Colors.Y}2{Colors.C}] Base64 Decode")
    print(f"  [{Colors.Y}3{Colors.C}] Base32 Encode")
    print(f"  [{Colors.Y}4{Colors.C}] Base32 Decode")
    print(f"  [{Colors.Y}5{Colors.C}] Hex Encode")
    print(f"  [{Colors.Y}6{Colors.C}] Hex Decode")
    print(f"  [{Colors.Y}7{Colors.C}] URL Encode")
    print(f"  [{Colors.Y}8{Colors.C}] URL Decode")

    choice = input(f"\n{Colors.C}Select: {Colors.RESET}")
    text = input(f"{Colors.C}Enter input: {Colors.RESET}")

    try:
        if choice == '1':
            print(f"\n{Colors.G}Base64: {Colors.W}{base64.b64encode(text.encode()).decode()}")
        elif choice == '2':
            print(f"\n{Colors.G}Decoded: {Colors.W}{base64.b64decode(text).decode()}")
        elif choice == '3':
            print(f"\n{Colors.G}Base32: {Colors.W}{base64.b32encode(text.encode()).decode()}")
        elif choice == '4':
            print(f"\n{Colors.G}Decoded: {Colors.W}{base64.b32decode(text).decode()}")
        elif choice == '5':
            print(f"\n{Colors.G}Hex: {Colors.W}{text.encode().hex()}")
        elif choice == '6':
            print(f"\n{Colors.G}Decoded: {Colors.W}{bytes.fromhex(text).decode()}")
        elif choice == '7':
            import urllib.parse
            print(f"\n{Colors.G}URL Encoded: {Colors.W}{urllib.parse.quote(text)}")
        elif choice == '8':
            import urllib.parse
            print(f"\n{Colors.G}Decoded: {Colors.W}{urllib.parse.unquote(text)}")
    except Exception as e:
        print_error(f"Error: {str(e)}")


# ─── XOR Cipher ──────────────────────────────────────────────────
def xor_cipher():
    print_header("XOR CIPHER")
    text = input(f"{Colors.C}Enter text: {Colors.RESET}").encode()
    key = input(f"{Colors.C}Enter XOR key: {Colors.RESET}").encode()

    if len(key) == 0:
        print_error("Key cannot be empty!")
        return

    encrypted = bytes([b ^ key[i % len(key)] for i, b in enumerate(text)])

    print(f"\n{Colors.Y}Encrypted (hex):{Colors.W} {encrypted.hex()}")
    print(f"{Colors.Y}Encrypted (b64):{Colors.W} {base64.b64encode(encrypted).decode()}")

    decrypted = bytes([b ^ key[i % len(key)] for i, b in enumerate(encrypted)])
    print(f"\n{Colors.G}Decrypted: {Colors.W}{decrypted.decode()}")


# ─── ROT13 / Caesar ──────────────────────────────────────────────
def caesar_cipher():
    print_header("ROT13 / CAESAR CIPHER")
    text = input(f"{Colors.C}Enter text: {Colors.RESET}")

    print(f"\n{Colors.Y}ROT13:{Colors.W} {text.translate(str.maketrans(string.ascii_uppercase + string.ascii_lowercase, string.ascii_uppercase[13:] + string.ascii_uppercase[:13] + string.ascii_lowercase[13:] + string.ascii_lowercase[:13]))}")

    try:
        shift = int(input(f"\n{Colors.C}Enter Caesar shift (1-25): {Colors.RESET}"))
    except ValueError:
        shift = 3

    shifted = string.ascii_uppercase[shift:] + string.ascii_uppercase[:shift] + string.ascii_lowercase[shift:] + string.ascii_lowercase[:shift]
    encrypted = text.translate(str.maketrans(string.ascii_uppercase + string.ascii_lowercase, shifted))

    print(f"\n{Colors.Y}Caesar (shift={shift}):{Colors.W} {encrypted}")

    decrypted = encrypted.translate(str.maketrans(shifted, string.ascii_uppercase + string.ascii_lowercase))
    print(f"{Colors.G}Decrypted: {Colors.W}{decrypted}")


# ─── Password Vault ──────────────────────────────────────────────
VAULT_FILE = "cyberwardenz_vault.enc"

def vault_manager():
    print_header("ENCRYPTED PASSWORD VAULT")
    print(f"  [{Colors.Y}1{Colors.C}] Create New Vault")
    print(f"  [{Colors.Y}2{Colors.C}] Add Entry")
    print(f"  [{Colors.Y}3{Colors.C}] View Vault")
    print(f"  [{Colors.Y}4{Colors.C}] Search Entry")
    print(f"  [{Colors.Y}5{Colors.C}] Delete Entry")

    choice = input(f"\n{Colors.C}Select: {Colors.RESET}")
    password = getpass.getpass(f"{Colors.C}Enter vault master password: {Colors.RESET}")

    key, salt = derive_key_from_password(password)

    if choice == '1':
        vault = {"entries": [], "created": str(datetime.now()), "salt": salt.hex()}
        save_vault(vault, key, salt)
        print_success("New vault created!")
    elif choice == '2':
        vault = load_vault(key)
        if vault is None:
            return
        site = input(f"{Colors.C}Site/Service: {Colors.RESET}")
        user = input(f"{Colors.C}Username: {Colors.RESET}")
        passw = getpass.getpass(f"{Colors.C}Password: {Colors.RESET}")
        notes = input(f"{Colors.C}Notes (optional): {Colors.RESET}")

        vault["entries"].append({
            "site": site, "username": user, "password": passw,
            "notes": notes, "added": str(datetime.now())
        })
        save_vault(vault, key, salt)
        print_success(f"Entry for '{site}' added!")
    elif choice == '3':
        vault = load_vault(key)
        if vault is None:
            return
        if not vault["entries"]:
            print_warning("Vault is empty.")
            return
        print(f"\n{Colors.G}{'#':<4} {'Site':<25} {'Username':<25} {'Password':<30} {'Added':<20}{Colors.RESET}")
        print("-" * 104)
        for i, e in enumerate(vault["entries"]):
            print(f"{Colors.W}{i+1:<4} {e['site']:<25} {e['username']:<25} {Colors.R}{e['password']:<30} {Colors.W}{e.get('added',''):<20}{Colors.RESET}")
    elif choice == '4':
        vault = load_vault(key)
        if vault is None:
            return
        query = input(f"{Colors.C}Search term: {Colors.RESET}").lower()
        found = [e for e in vault["entries"] if query in e["site"].lower() or query in e["username"].lower()]
        if not found:
            print_warning("No matching entries found.")
        for e in found:
            print(f"\n  {Colors.Y}Site:{Colors.W}     {e['site']}")
            print(f"  {Colors.Y}User:{Colors.W}     {e['username']}")
            print(f"  {Colors.Y}Password:{Colors.W} {Colors.R}{e['password']}{Colors.W}")
            if e.get('notes'):
                print(f"  {Colors.Y}Notes:{Colors.W}    {e['notes']}")
    elif choice == '5':
        vault = load_vault(key)
        if vault is None:
            return
        idx = int(input(f"{Colors.C}Entry number to delete: {Colors.RESET}")) - 1
        if 0 <= idx < len(vault["entries"]):
            removed = vault["entries"].pop(idx)
            save_vault(vault, key, salt)
            print_success(f"Deleted entry: {removed['site']}")
        else:
            print_error("Invalid entry number.")


def save_vault(vault, key, salt):
    if "salt" not in vault:
        vault["salt"] = salt.hex()
    data = json.dumps(vault).encode()
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, data, None)
    with open(VAULT_FILE, "wb") as f:
        f.write(salt + nonce + ct)


def load_vault(key):
    if not os.path.isfile(VAULT_FILE):
        print_error("Vault not found! Create one first (Option 1).")
        return None
    try:
        with open(VAULT_FILE, "rb") as f:
            raw = f.read()
        salt, nonce, ct = raw[:16], raw[16:28], raw[28:]
        aesgcm = AESGCM(key)
        data = aesgcm.decrypt(nonce, ct, None)
        return json.loads(data.decode())
    except Exception:
        print_error("Wrong password or corrupted vault!")
        return None


# ─── Main Menu Loop ──────────────────────────────────────────────
def main():
    while True:
        clear_screen()
        print(BANNER)
        print(MENU)

        choice = input(f"{Colors.M}{Colors.BRIGHT}  CyberWardenZ ▸ Select option: {Colors.RESET}").strip()

        try:
            if choice == '1':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                aes_encrypt_text() if sub == 'E' else aes_decrypt_text()
            elif choice == '2':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                aes_encrypt_file() if sub == 'E' else aes_decrypt_file()
            elif choice == '3':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                aes_gcm_encrypt() if sub == 'E' else aes_gcm_decrypt()
            elif choice == '4':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                chacha20_encrypt() if sub == 'E' else chacha20_decrypt()
            elif choice == '5':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                triple_des_encrypt() if sub == 'E' else triple_des_decrypt()
            elif choice == '6':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                blowfish_encrypt() if sub == 'E' else blowfish_decrypt()
            elif choice == '7':
                rsa_keygen()
            elif choice == '8':
                sub = input(f"  [{Colors.Y}E{Colors.C}]ncrypt or [{Colors.Y}D{Colors.C}]ecrypt? ").upper()
                rsa_encrypt_text() if sub == 'E' else rsa_decrypt_text()
            elif choice == '9':
                sub = input(f"  [{Colors.Y}S{Colors.C}]ign or [{Colors.Y}V{Colors.C}]erify? ").upper()
                rsa_sign() if sub == 'S' else rsa_verify()
            elif choice == '10':
                sub = input(f"  [{Colors.Y}S{Colors.C}]ign or [{Colors.Y}V{Colors.C}]erify? ").upper()
                ed25519_sign() if sub == 'S' else ed25519_verify()
            elif choice == '11':
                multi_hash()
            elif choice == '12':
                hmac_compute()
            elif choice == '13':
                file_integrity()
            elif choice == '14':
                password_generator()
            elif choice == '15':
                password_strength()
            elif choice == '16':
                key_derivation()
            elif choice == '17':
                encoding_tools()
            elif choice == '18':
                xor_cipher()
            elif choice == '19':
                caesar_cipher()
            elif choice == '20':
                vault_manager()
            elif choice == '0':
                print(f"\n{Colors.C}{Colors.BRIGHT}  Thanks for using CyberWardenZ! Stay Secure.{Colors.RESET}\n")
                sys.exit(0)
            else:
                print_error("Invalid option!")

        except Exception as e:
            print_error(f"An error occurred: {str(e)}")

        input(f"\n{Colors.C}Press Enter to continue...{Colors.RESET}")


if __name__ == "__main__":
    main()
