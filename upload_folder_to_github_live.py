#!/usr/bin/env python3

import os
import subprocess
import time
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich.prompt import Prompt

# Inisialisasi Console untuk styling
console = Console()

# Fungsi untuk menjalankan perintah shell
def run_command(command):
    process = subprocess.run(command, shell=True, text=True, capture_output=True)
    return process.stdout, process.stderr

# Fungsi untuk menampilkan tabel dan status
def display_step(step_title, steps):
    table = Table(title=step_title, title_style="bold cyan", style="bold white on grey23")
    table.add_column("Step", style="magenta", justify="right")
    table.add_column("Action", style="green")
    table.add_column("Status", style="yellow")
    
    for step, action, status in steps:
        table.add_row(step, action, status)
    console.print(table)
    time.sleep(0.5)  # Efek animasi sederhana

# Mulai Proses
console.print(Text("=== GitHub Folder Upload & Live Deploy - Retro Modern Edition! ===", style="bold green"))
console.print("Panduan step-by-step akan ditampilkan dalam tabel stylish hingga live.")
console.print("Pastikan Git dan 'rich' terinstal. Jika belum:")
console.print("- Termux/Linux: 'pkg install git && pip install rich'")
console.print("- Windows: Instal Git dari https://git-scm.com & 'pip install rich'")
console.input("Tekan Enter untuk memulai...")

# Langkah 1: Inisialisasi Git
display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", "Running"),
    ("1.2", "Set Git identity", "Pending")
])
if not os.path.exists(".git"):
    stdout, stderr = run_command("git init -b main")
    display_step("Step 1: Initialize Git Repository", [
        ("1.1", "Check and init Git with 'main' branch", "Done"),
        ("1.2", "Set Git identity", "Pending")
    ])
else:
    display_step("Step 1: Initialize Git Repository", [
        ("1.1", "Check and init Git with 'main' branch", "Skipped (Exists)"),
        ("1.2", "Set Git identity", "Pending")
    ])

git_name = Prompt.ask("Masukkan nama GitHub kamu (misal: kusnadi3128)")
git_email = Prompt.ask("Masukkan email GitHub kamu (misal: kiolaazka@gmail.com)")
run_command(f"git config user.name \"{git_name}\"")
run_command(f"git config user.email \"{git_email}\"")
run_command("git config --global --add safe.directory \"$(pwd)\"")
display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", "Done"),
    ("1.2", "Set Git identity", "Done")
])

# Langkah 2: Commit Semua File
display_step("Step 2: Commit All Files", [
    ("2.1", "Add all files and subfolders", "Running"),
    ("2.2", "Create initial commit", "Pending")
])
run_command("git add .")
stdout, stderr = run_command("git commit -m \"Initial commit: Upload all files from folder\"")
display_step("Step 2: Commit All Files", [
    ("2.1", "Add all files and subfolders", "Done"),
    ("2.2", "Create initial commit", "Done")
])

# Langkah 3: Push ke GitHub
display_step("Step 3: Push to GitHub", [
    ("3.1", "Set remote repository", "Pending"),
    ("3.2", "Push all files", "Pending")
])
github_user = Prompt.ask("Masukkan username GitHub kamu (misal: kusnadi3128)")
console.print("Buka [bold blue]https://github.com/new[/bold blue], buat repo baru (misal: 'my-folder-upload'), Public, tanpa README.")
repo_url = Prompt.ask("Masukan URL repo (contoh: https://github.com/kusnadi3128/my-folder-upload.git)")
run_command(f"git remote add origin \"{repo_url}\"")
pat = Prompt.ask("Masukkan Personal Access Token (PAT) dari GitHub (Settings > Developer settings > Personal access tokens, scope 'repo')", password=True)
push_command = f"git push https://{github_user}:{pat}@github.com/{github_user}/{os.path.basename(repo_url[:-4])}.git main"
stdout, stderr = run_command(push_command)
if stderr:
    console.print(f"[red]Error: {stderr}[/red]")
else:
    display_step("Step 3: Push to GitHub", [
        ("3.1", "Set remote repository", "Done"),
        ("3.2", "Push all files", "Done")
    ])
    console.print(f"Verifikasi di: [bold blue]{repo_url}[/bold blue]")

# Langkah 4: Deploy ke GitHub Pages (Live Server)
display_step("Step 4: Deploy to GitHub Pages (Live Server)", [
    ("4.1", "Open Pages settings", "Running"),
    ("4.2", "Configure and save", "Pending")
])
console.print(f"Buka [bold blue]{repo_url}/settings/pages[/bold blue] di browser sekarang.")
console.print("Pilih [bold green]'Source: Deploy from a branch'[/bold green] > [bold cyan]Branch: 'main'[/bold cyan] > [bold cyan]Folder: '/ (root)'[/bold cyan] > Klik [bold green]'Save'[/bold green].")
console.print("Tunggu 1-10 menit, lalu cek live di: [bold blue]https://{github_user}.github.io/{os.path.basename(repo_url[:-4])}/[/bold blue]")
console.print("Jika Pages tidak muncul, pastikan repo Public (Settings > General > Danger Zone).")
confirm = Prompt.ask("Apakah Anda sudah menyimpan pengaturan Pages? (ya/tidak)", choices=["ya", "tidak"], default="tidak")
if confirm.lower() == "ya":
    display_step("Step 4: Deploy to GitHub Pages (Live Server)", [
        ("4.1", "Open Pages settings", "Done"),
        ("4.2", "Configure and save", "Done")
    ])
else:
    display_step("Step 4: Deploy to GitHub Pages (Live Server)", [
        ("4.1", "Open Pages settings", "Done"),
        ("4.2", "Configure and save", "Pending (Manual)")
    ])
    console.print("[yellow]Silakan selesaikan pengaturan Pages secara manual.[/yellow]")

# Selesai
console.print(Text("=== Upload dan Deploy Selesai! ✅ ===", style="bold green"))
console.print(f"Folder di-upload ke: [bold blue]{repo_url}[/bold blue]")
console.print(f"Live (jika Pages aktif): [bold blue]https://{github_user}.github.io/{os.path.basename(repo_url[:-4])}/[/bold blue]")
console.print("Jika ada error, cek log di atas atau ulangi langkah yang gagal.")
