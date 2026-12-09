"""Local non-secret preferences."""
import json
from config import SETTINGS_FILE, DATA_DIR
from core.security import secure_write, ensure_private_dir

DEFAULTS = {"default_length": 16, "default_count": 5}
def load_settings():
    ensure_private_dir(DATA_DIR)
    try:
        data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        return {**DEFAULTS, **{k:v for k,v in data.items() if k in DEFAULTS}}
    except (OSError, ValueError, TypeError):
        return DEFAULTS.copy()
def save_settings(settings):
    clean = {k: settings[k] for k in DEFAULTS if k in settings}
    secure_write(SETTINGS_FILE, json.dumps(clean, indent=2))
