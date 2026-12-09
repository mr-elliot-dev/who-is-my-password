# Who Is My Password? 🔐

**Kali Linux exclusive • x86_64 • Offline-first • CLI only**

A local password hygiene toolkit for secure password generation, password-strength checks, personal-information exposure warnings, and an encrypted password vault.

> **Safety and privacy:** Use only to assess passwords you own. The personal audit checks a password locally against details you type; it does **not** create targeted wordlists, attempt logins, or contact a network service. Never enter someone else's personal information. Avoid reusing your vault master password.

## Features

- `secrets`-based generator: 8–128 characters, selectable character groups, batch generation.
- Local analyzer: rough entropy estimate, common-password check, repeats, sequences, and personal-term matches.
- Personal audit: first/last name, nickname, DOB, family detail, and phone fragments are used only in memory for that check.
- Encrypted vault: Fernet authenticated encryption with a per-vault random salt and scrypt key derivation.
- Metadata-only history: timestamps, generated length, and event label; **never stores generated password values**.
- Optional clipboard integration via `pyperclip` and Kali clipboard utilities.
- Rich/Colorama terminal UI.

Entropy is an approximation based on character classes, not a guarantee of crack time. A password manager's randomly generated unique passwords and MFA are recommended.

## Requirements

- Kali Linux Rolling, 64-bit (`x86_64`).
- Python 3 supported by the installed Kali release (Python 3.10+).
- Internet is needed only to install dependencies; normal app operation is offline.

## Kali Linux installation

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git xclip
# Optional alternative clipboard provider:
sudo apt install -y xsel

git clone https://github.com/YOUR_USERNAME/who-is-my-password.git
cd who-is-my-password

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

The program checks `/etc/os-release` and CPU architecture and refuses to run outside Kali x86_64.

### Add the `whoismypassword` command

From the project directory, with the virtual environment created:

```bash
mkdir -p "$HOME/.local/bin"
cat > "$HOME/.local/bin/whoismypassword" <<'EOF'
#!/bin/sh
PROJECT_DIR="$HOME/who-is-my-password"
exec "$PROJECT_DIR/.venv/bin/python" "$PROJECT_DIR/main.py" "$@"
EOF
chmod +x "$HOME/.local/bin/whoismypassword"
```

If you cloned elsewhere, update `PROJECT_DIR`. Ensure `$HOME/.local/bin` is in `PATH`:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
whoismypassword
```

For Bash, add the PATH line to `~/.bashrc` instead.

## Tests

Install pytest, then run:

```bash
pip install pytest
python -m pytest -q
```

## Data and security

- Vault/settings/history are stored under `~/.local/share/who-is-my-password/` (override with `WIMP_DATA_DIR`).
- Directory permissions are restricted to `0700`; files are written with `0600` permissions where supported.
- Vault content is encrypted. Losing the master password means the vault cannot be recovered.
- History contains metadata only. It is not a record of old plaintext passwords.
- Clipboard contents may remain available to other local processes or clipboard managers. Clear the clipboard after use.
- Python cannot guarantee secure memory erasure; deleting variables is not cryptographic memory wiping.
- Back up the encrypted vault file securely. Do not commit your data directory.

## Menu

1. Secure Password Generator
2. Multiple Password Generator
3. Password Strength Analyzer
4. Personal Security Audit
5. Encrypted Password Vault
6. Password History
7. Settings
8. About
9. Exit

## GitHub publishing

```bash
git init
git add .
git commit -m "Release Who Is My Password v1.0.0"
git branch -M main
git remote add origin git@github.com:YOUR_USERNAME/who-is-my-password.git
git push -u origin main
```

Create a GitHub release tagged `v1.0.0`. Never upload `~/.local/share/who-is-my-password/`, real passwords, personal audit inputs, or test vaults.

## Version

**1.0.0** — Initial Kali Linux x86_64 release.

Developer: Nur Mohammad
