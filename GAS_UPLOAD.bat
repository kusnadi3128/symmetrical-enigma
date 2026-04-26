@echo off
title GitHub Uploader Fixer - Retro Edition
color 0A
cls

echo ======================================================
echo    PYTHON PATH AUTO-FIXER & RUNNER
echo ======================================================
echo.

:: 1. Definisikan Lokasi Python Kamu (Berdasarkan where.exe tadi)
set "PY_DIR=%USERPROFILE%\AppData\Local\Programs\Python\Python311"
set "PATH=%PY_DIR%;%PY_DIR%\Scripts;%PATH%"

echo [+] Mencoba memanggil Python dari: %PY_DIR%
echo.

:: 2. Cek apakah Python beneran ada di sana
if not exist "%PY_DIR%\python.exe" (
    color 0C
    echo [ERROR] Python tidak ditemukan di folder Programs!
    echo Silakan cek kembali folder instalasi kamu.
    pause
    exit
)

:: 3. Cek/Instal Library Rich (Penting untuk tampilan skrip kamu)
echo [+] Memastikan library 'rich' terinstal...
"%PY_DIR%\python.exe" -m pip install rich --quiet

echo [+] Menjalankan skrip utama...
echo.
echo ------------------------------------------------------
:: 4. Jalankan Skrip Python kamu
"%PY_DIR%\python.exe" upload_folder_to_github_live.py

echo ------------------------------------------------------
echo.
echo [SELESAI] Tekan apa saja untuk keluar.
pause