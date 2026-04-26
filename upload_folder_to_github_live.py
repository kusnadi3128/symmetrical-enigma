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
    time.sleep(0.5)

# --- Mulai Proses ---
console.print(Text("=== GitHub Folder Upload & Live Deploy - Retro Modern Edition! ===", style="bold green"))
console.print("Panduan step-by-step akan ditampilkan dalam tabel stylish hingga live.")
console.print("Pastikan Git dan 'rich' terinstal.")
console.input("[bold yellow]Tekan Enter untuk memulai...[/bold yellow]")

# Langkah 1: Inisialisasi Git
display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", "Running"),
    ("1.2", "Set Git identity", "Pending")
])

if not os.path.exists(".git"):
    run_command("git init -b main")
    status_1_1 = "Done"
else:
    status_1_1 = "Skipped (Exists)"

git_name = Prompt.ask("Masukkan nama GitHub kamu (misal: kusnadi3128)")
git_email = Prompt.ask("Masukkan email GitHub kamu (misal: kiolaazka@gmail.com)")

run_command(f"git config user.name \"{git_name}\"")
run_command(f"git config user.email \"{git_email}\"")
run_command("git config --global --add safe.directory \"*\"")

display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", status_1_1),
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

github_user = Prompt.ask("Masukkan username GitHub kamu")
console.print("Buka [bold blue]https://github.com/new[/bold blue], buat repo baru, Public, tanpa README.")
repo_url = Prompt.ask("Masukan URL repo (contoh: https://github.com/user/repo.git)")

# Bersihkan remote lama jika ada agar tidak error
run_command("git remote remove origin")
run_command(f"git remote add origin \"{repo_url}\"")

# Masukkan Token (password=False agar terlihat saat diketik/paste)
pat = Prompt.ask("[bold yellow]Masukkan Token (PAT)[/bold yellow]", password=False)

# Mengambil nama repo dari URL
repo_name = repo_url.split("/")[-1].replace(".git", "")

# Perintah push dengan token
push_command = f"git push https://{github_user}:{pat}@github.com/{github_user}/{repo_name}.git main"

console.print("[yellow]Sedang mengupload file... Mohon tunggu.[/yellow]")
stdout, stderr = run_command(push_command)

if "error" in stderr.lower() or "fatal" in stderr.lower():
    console.print(f"[red]Error saat Push: {stderr}[/red]")
else:
    display_step("Step 3: Push to GitHub", [
        ("3.1", "Set remote repository", "Done"),
        ("3.2", "Push all files", "Done")
    ])

# Langkah 4: Deploy ke GitHub Pages
display_step("Step 4: GitHub Pages Information", [
    ("4.1", "Deployment Instructions", "Ready")
])
console.print(f"Buka [bold blue]{repo_url}/settings/pages[/bold blue]")
console.print("Pilih [bold green]'Source: Deploy from a branch'[/bold green] > [bold cyan]Branch: 'main'[/bold cyan] > Klik [bold green]'Save'[/bold green].")

# Selesai
console.print(Text("\n=== Upload Selesai! ✅ ===", style="bold green"))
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
    time.sleep(0.5)

# --- Mulai Proses ---
console.print(Text("=== GitHub Folder Upload & Live Deploy - Retro Modern Edition! ===", style="bold green"))
console.print("Panduan step-by-step akan ditampilkan dalam tabel stylish hingga live.")
console.print("Pastikan Git dan 'rich' terinstal.")
console.input("[bold yellow]Tekan Enter untuk memulai...[/bold yellow]")

# Langkah 1: Inisialisasi Git
display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", "Running"),
    ("1.2", "Set Git identity", "Pending")
])

if not os.path.exists(".git"):
    run_command("git init -b main")
    status_1_1 = "Done"
else:
    status_1_1 = "Skipped (Exists)"

git_name = Prompt.ask("Masukkan nama GitHub kamu (misal: kusnadi3128)")
git_email = Prompt.ask("Masukkan email GitHub kamu (misal: kiolaazka@gmail.com)")

run_command(f"git config user.name \"{git_name}\"")
run_command(f"git config user.email \"{git_email}\"")
run_command("git config --global --add safe.directory \"*\"")

display_step("Step 1: Initialize Git Repository", [
    ("1.1", "Check and init Git with 'main' branch", status_1_1),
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

github_user = Prompt.ask("Masukkan username GitHub kamu")
console.print("Buka [bold blue]https://github.com/new[/bold blue], buat repo baru, Public, tanpa README.")
repo_url = Prompt.ask("Masukan URL repo (contoh: https://github.com/user/repo.git)")

# Bersihkan remote lama jika ada agar tidak error
run_command("git remote remove origin")
run_command(f"git remote add origin \"{repo_url}\"")

# Masukkan Token (password=False agar terlihat saat diketik/paste)
pat = Prompt.ask("[bold yellow]Masukkan Token (PAT)[/bold yellow]", password=False)

# Mengambil nama repo dari URL
repo_name = repo_url.split("/")[-1].replace(".git", "")

# Perintah push dengan token
push_command = f"git push https://{github_user}:{pat}@github.com/{github_user}/{repo_name}.git main"

console.print("[yellow]Sedang mengupload file... Mohon tunggu.[/yellow]")
stdout, stderr = run_command(push_command)

if "error" in stderr.lower() or "fatal" in stderr.lower():
    console.print(f"[red]Error saat Push: {stderr}[/red]")
else:
    display_step("Step 3: Push to GitHub", [
        ("3.1", "Set remote repository", "Done"),
        ("3.2", "Push all files", "Done")
    ])

# Langkah 4: Deploy ke GitHub Pages
display_step("Step 4: GitHub Pages Information", [
    ("4.1", "Deployment Instructions", "Ready")
])
console.print(f"Buka [bold blue]{repo_url}/settings/pages[/bold blue]")
console.print("Pilih [bold green]'Source: Deploy from a branch'[/bold green] > [bold cyan]Branch: 'main'[/bold cyan] > Klik [bold green]'Save'[/bold green].")

# Selesai
console.print(Text("\n=== Upload Selesai! ✅ ===", style="bold green"))
console.print(f"Cek repository Anda di: [bold blue]{repo_url}[/bold blue]")