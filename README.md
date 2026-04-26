---

```markdown
# 🚀 GitHub Folder Upload & Live Deploy

Skrip Python otomatis dengan tampilan **Retro Modern** untuk mengunggah folder lokal ke GitHub Repository dan mengaktifkan GitHub Pages secara instan.

## 📋 Prasyarat (Persiapan Awal)

Sebelum menjalankan skrip, pastikan kamu sudah menyiapkan dua hal ini:

1. **Git Terinstal**: [Download Git for Windows](https://git-scm.com/downloads).
2. **Personal Access Token (PAT)**: 
   - Buka GitHub **Settings > Developer Settings > Personal access tokens > Tokens (classic)**.
   - Klik **Generate new token (classic)**.
   - **WAJIB:** Centang bagian **`repo`**.
   - Simpan token tersebut (diawali dengan `ghp_...`).

---

## 🛠️ Cara Menjalankan dari Nol (Windows)

### 1. Instalasi Python
Jika kamu belum punya Python, ikuti langkah krusial ini:
- Download installer dari [python.org](https://www.python.org/downloads/).
- **PENTING:** Saat instalasi dimulai, **Centang kotak "Add Python to PATH"**.
- Selesaikan instalasi.

### 2. Bypass Microsoft Store (Jika Perlu)
Jika kamu mengetik `python` tapi diarahkan ke Windows Store:
- Buka Start Menu > Ketik **"Manage app execution aliases"**.
- Matikan (OFF) semua tombol untuk `python.exe` dan `python3.exe`.

### 3. Instal Library Pendukung
Buka PowerShell atau CMD, lalu jalankan perintah berikut untuk menginstal tampilan interface skrip:
```powershell
pip install rich
```

### 4. Jalankan Skrip
Masuk ke folder tempat kamu menyimpan skrip ini, lalu jalankan:
```powershell
python upload_folder_to_github_live.py
```

---

## 📖 Panduan Penggunaan Skrip

Setelah skrip berjalan, kamu hanya perlu mengikuti instruksi di layar:

1. **Identitas Git**: Masukkan Nama dan Email GitHub kamu.
2. **URL Repo**: Buat repository baru di web GitHub (kosong, tanpa README), lalu copy link `.git`-nya (contoh: `https://github.com/user/repo.git`).
3. **Token (PAT)**: Masukkan token `ghp_...` yang sudah kamu buat tadi.
4. **Deploy**: Skrip akan memberikan link menuju pengaturan **GitHub Pages**. Kamu tinggal pilih branch `main` dan klik **Save**.

---

## ⚠️ Troubleshooting (Masalah Umum)

| Masalah | Solusi |
| :--- | :--- |
| **Error 403 (Permission Denied)** | Token kamu tidak punya akses `repo`. Buat token baru dan pastikan kotak `repo` dicentang. |
| **Python not found** | Jalankan ulang installer Python dan pastikan centang "Add to PATH", atau gunakan file `.bat` fixer. |
| **Remote origin already exists** | Jalankan perintah `git remote remove origin` di terminal sebelum mengulang skrip. |

---

**Dibuat dengan ❤️ untuk kemudahan otomasi GitHub.**
```

---

### Tips Tambahan:
Karena skrip kamu menggunakan library `rich`, pastikan saat kamu membagikan tool ini ke orang lain, mereka juga tahu untuk melakukan `pip install rich`. Jika ingin lebih keren, kamu bisa buatkan file satu klik bernama `INSTALL_MANDATORY.bat` yang isinya:

```batch
@echo off
pip install rich
echo Library terinstal! Silakan jalankan script Python sekarang.
pause
```
