"""Application configuration."""
from pathlib import Path
import os

APP_NAME = "Who Is My Password?"
VERSION = "1.0.0"
DATA_DIR = Path(os.environ.get("WIMP_DATA_DIR", Path.home() / ".local" / "share" / "who-is-my-password"))
VAULT_FILE = DATA_DIR / "vault.enc"
SETTINGS_FILE = DATA_DIR / "settings.json"
HISTORY_FILE = DATA_DIR / "history.json"
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128
SPECIAL_CHARS = "@#$_&-+!*"
