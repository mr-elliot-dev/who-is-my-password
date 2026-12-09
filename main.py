#!/usr/bin/env python3
"""Who Is My Password? — Kali Linux local password security toolkit."""
import platform, sys, os
from getpass import getpass
from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.table import Table
from colorama import just_fix_windows_console
from config import VERSION, MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH
from core.generator import generate_password, generate_multiple
from core.analyzer import analyze_password
from core.personal_audit import audit_password
from modules.clipboard import copy_text
from modules.history import add_event, get_history
from modules.settings import load_settings, save_settings
from modules.vault import Vault, VaultError
from utils.banner import show_banner

console = Console()
def require_kali():
    if platform.system() != "Linux":
        console.print("[red]This application supports Kali Linux only.[/red]")
        return False
    try:
        os_release = open("/etc/os-release", encoding="utf-8").read().lower()
    except OSError:
        console.print("[red]Cannot verify Kali Linux.[/red]")
        return False
    if "kali" not in os_release:
        console.print("[red]Kali Linux was not detected. Exiting.[/red]")
        return False
    if platform.machine() not in ("x86_64", "amd64"):
        console.print("[red]This release supports x86_64 only.[/red]")
        return False
    return True

def show_analysis(result):
    console.print(f"\n[bold]Strength:[/bold] {result['strength']}  [bold]Estimated entropy:[/bold] {result['entropy_bits']} bits")
    console.print(f"[bold]Length:[/bold] {result['length']}")
    if result["findings"]:
        for finding in result["findings"]: console.print(f"  [yellow]• {finding}[/yellow]")
    else: console.print("[green]No obvious weaknesses detected by these local checks.[/green]")

def generator(settings, multiple=False):
    default_len = settings["default_length"]
    length = int(Prompt.ask("Password length (8–128)", default=str(default_len)))
    count = int(Prompt.ask("How many passwords (1–100)", default=str(settings["default_count"]))) if multiple else 1
    groups = {k: Confirm.ask(f"Include {k}?", default=True) for k in ("uppercase","lowercase","numbers","special")}
    passwords = generate_multiple(count, length=length, **groups)
    table = Table("No.", "Generated password")
    for i, pw in enumerate(passwords, 1): table.add_row(str(i), pw)
    console.print(table)
    add_event(length, "Generated")
    if Confirm.ask("Copy the first password to clipboard?", default=False):
        ok, msg = copy_text(passwords[0]); console.print(msg, style="green" if ok else "yellow")

def analyzer():
    pw = getpass("Enter password (input hidden): ")
    show_analysis(analyze_password(pw))
    del pw

def personal_audit():
    pw = getpass("Password to audit (input hidden): ")
    fields = {}
    for key, label in [("first_name","First name"),("last_name","Last name"),("nickname","Nickname"),
                       ("date_of_birth","Date of birth"),("family_information","Family information"),
                       ("phone_number","Phone number")]:
        fields[key] = Prompt.ask(label, default="")
    result = audit_password(pw, **fields)
    show_analysis(result)
    console.print("[dim]Details are processed locally and are not saved.[/dim]")
    del pw, fields

def vault_menu():
    master = getpass("Vault master password (12+ characters): ")
    try: vault = Vault(master)
    except VaultError as exc:
        console.print(f"[red]{exc}[/red]"); return
    del master
    while True:
        console.print("\n[bold cyan]Vault[/bold cyan]  1 Add  2 List  3 Reveal  4 Delete  0 Back")
        choice = Prompt.ask("Select", choices=["1","2","3","4","0"])
        try:
            if choice == "0": break
            if choice == "1":
                label = Prompt.ask("Entry label"); username = Prompt.ask("Username/email", default="")
                password = getpass("Account password: "); notes = Prompt.ask("Notes", default="")
                vault.add(label, username, password, notes); del password
                console.print("[green]Encrypted entry saved.[/green]")
            elif choice == "2":
                rows = vault.list_entries()
                for item in rows: console.print(f"{item['id']}  {item['label']}  {item['username']}")
                if not rows: console.print("[dim]Vault is empty.[/dim]")
            elif choice == "3":
                item = vault.get(Prompt.ask("Entry ID"))
                console.print(f"Label: {item['label']}\nUsername: {item['username']}\nPassword: [bold]{item['password']}[/bold]\nNotes: {item['notes']}")
            elif choice == "4":
                vault.delete(Prompt.ask("Entry ID")); console.print("[green]Deleted.[/green]")
        except (VaultError, OSError) as exc: console.print(f"[red]{exc}[/red]")

def main():
    just_fix_windows_console()
    if not require_kali(): return 1
    settings = load_settings()
    while True:
        show_banner(console)
        console.print("\n[bold]MAIN MENU[/bold]\n1. Secure Password Generator\n2. Multiple Password Generator\n3. Password Strength Analyzer\n4. Personal Security Audit\n5. Encrypted Password Vault\n6. Password History\n7. Settings\n8. About\n9. Exit")
        choice = Prompt.ask("Choose", choices=[str(i) for i in range(1,10)])
        try:
            if choice == "1": generator(settings)
            elif choice == "2": generator(settings, True)
            elif choice == "3": analyzer()
            elif choice == "4": personal_audit()
            elif choice == "5": vault_menu()
            elif choice == "6":
                table = Table("Time (UTC)", "Length", "Event")
                for row in get_history(): table.add_row(row["time"], str(row["length"]), row["label"])
                console.print(table)
            elif choice == "7":
                settings["default_length"] = int(Prompt.ask("Default length", default=str(settings["default_length"])))
                if not 8 <= settings["default_length"] <= 128: raise ValueError("Default length must be 8–128.")
                settings["default_count"] = int(Prompt.ask("Default count", default=str(settings["default_count"])))
                if not 1 <= settings["default_count"] <= 100: raise ValueError("Default count must be 1–100.")
                save_settings(settings); console.print("[green]Settings saved.[/green]")
            elif choice == "8":
                console.print(f"{VERSION} | Kali Linux x86_64 | Offline-first | Developer: Nur Mohammad")
                console.print("Personal password hygiene only. Never use this tool to target another person.")
            else: return 0
        except (ValueError, TypeError) as exc: console.print(f"[red]Input error: {exc}[/red]")
        except KeyboardInterrupt: console.print("\n[yellow]Cancelled.[/yellow]")
        Prompt.ask("\nPress Enter to continue", default="")

if __name__ == "__main__":
    sys.exit(main())
