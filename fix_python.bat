@echo off
setlocal
echo === Python Path Fixer (Retro Style) ===
echo.

:: Mencari lokasi Python asli di folder Programs
set "PYTHON_PATH=%USERPROFILE%\AppData\Local\Programs\Python\Python311"

if exist "%PYTHON_PATH%\python.exe" (
    echo [OK] Python ditemukan di: %PYTHON_PATH%
    
    :: Menambahkan Python dan Scripts ke PATH User secara permanen
    setx PATH "%PYTHON_PATH%;%PYTHON_PATH%\Scripts;%PATH%"
    
    echo.
    echo === BERHASIL! ===
    echo Jalur Python telah ditambahkan ke urutan utama.
    echo Silakan TUTUP dan BUKA LAGI PowerShell Anda.
) else (
    echo [ERROR] Python 3.11 tidak ditemukan di lokasi standar.
    echo Pastikan Python sudah terinstal di folder AppData.
)

pause