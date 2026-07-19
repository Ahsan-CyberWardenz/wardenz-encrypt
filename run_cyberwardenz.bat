@echo off
title CyberWardenZ - Advanced Encryption Tool
color 0C
echo ================================================
echo    CyberWardenZ - Advanced Encryption Tool
echo ================================================
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [!] Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

echo [*] Installing dependencies...
pip install cryptography colorama -q 2>nul

echo [*] Launching CyberWardenZ...
echo.
python "%~dp0wardenz_encrypt.py"
pause
