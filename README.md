<p align="center">
  <img src="readme_header.png" alt="CyberWardenZ Banner" width="100%">
</p>

<h1 align="center">CyberWardenZ - Advanced Encryption Suite</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-00ff41?style=for-the-badge" alt="MIT">
  <img src="https://img.shields.io/badge/Version-2.0-00ffff?style=for-the-badge" alt="v2.0">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-ff0040?style=for-the-badge" alt="Platform">
  <img src="https://img.shields.io/badge/Status-Active-00ff41?style=for-the-badge" alt="Status">
</p>

<p align="center">
  <b>Advanced multi-algorithm encryption, decryption, hashing and security toolkit for cybersecurity professionals and researchers.</b>
</p>

---

## Features

### Symmetric Encryption
| Algorithm | Mode | Status |
|-----------|------|--------|
| AES-256-CBC | CBC with PKCS7 | Supported |
| AES-256-GCM | Authenticated | Supported |
| ChaCha20-Poly1305 | AEAD | Supported |
| Triple DES | CBC | Supported |
| Blowfish | CBC (AES-backed) | Supported |

### Asymmetric Encryption
| Algorithm | Key Size | Use Case |
|-----------|----------|----------|
| RSA | 2048-bit | Encrypt/Decrypt |
| RSA PSS | 2048-bit | Digital Signatures |
| Ed25519 | 256-bit | Signing & Verification |

### Hashing & Integrity
- Multi-algorithm hashing (MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA3-256, SHA3-512, BLAKE2b, BLAKE2s)
- HMAC message authentication (MD5, SHA1, SHA256, SHA512)
- File integrity checker (SHA-256)

### Password & Key Tools
- Secure password generator (crypto-random)
- Password strength analyzer (entropy + scoring)
- Key derivation (PBKDF2 480K iterations, Scrypt)

### Encoding & Utility
- Base64 / Base32 / Hex / URL encoding
- XOR cipher (custom key)
- ROT13 / Caesar cipher
- Encrypted password vault (AES-GCM)

---

## Quick Start

### Installation

```bash
git clone https://github.com/yourusername/wardenz-encrypt.git
cd wardenz-encrypt
pip install -r requirements.txt
```

### Run

```bash
python wardenz_encrypt.py
```

Or double-click `run_cyberwardenz.bat` (Windows) - it auto-installs dependencies.

---

## Usage

### AES-256 Text Encryption
```python
# Launch tool and select option 1
# Enter plaintext -> Enter password -> Get encrypted output
```

### RSA Key Generation
```python
# Select option 7
# Generates rsa_private.pem and rsa_public.pem
```

### Password Vault
```python
# Select option 20
# Create vault -> Add entries -> All encrypted with AES-GCM
```

---

## Project Structure

```
wardenz-encrypt/
├── wardenz_encrypt.py          # Main application (1100+ lines)
├── run_cyberwardenz.bat        # Windows launcher
├── requirements.txt            # Python dependencies
├── readme_header.png           # GitHub banner
├── banner_1280x640.png         # Repo social preview
├── banner_1500x500.png         # Profile banner
├── banner_1280x320.png         # Compact banner
├── CyberWardenZ_Poster.png     # Project poster
└── generate_poster.py          # Poster generator
```

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.8+ | Core language |
| cryptography | Encryption algorithms |
| colorama | Terminal colors |
| Pillow | Image generation |

---

## Security Notes

- All encryption uses industry-standard algorithms
- AES-GCM provides authenticated encryption (confidentiality + integrity)
- RSA uses OAEP padding (not vulnerable to chosen-ciphertext attacks)
- PBKDF2 uses 480,000 iterations (OWASP recommended)
- Scrypt uses memory-hard parameters (N=16384, r=8, p=1)
- Passwords are never stored in plain text
- Vault is encrypted with AES-256-GCM

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## Author

**Your Name** - [GitHub Profile](https://github.com/yourusername)

---

## Contributing

Contributions are welcome! Feel free to open issues or submit PRs.

```bash
# Fork the repo
# Create your branch
git checkout -b feature/your-feature
# Commit changes
git commit -m 'Add your feature'
# Push to branch
git push origin feature/your-feature
# Open a Pull Request
```

---

<p align="center">
  <img src="readme_header.png" alt="CyberWardenZ" width="60%">
  <br>
  <sub>Stay Secure. Stay Vigilant.</sub>
</p>
