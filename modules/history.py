"""Metadata-only password history. Actual passwords are never written here."""
import json
from datetime import datetime, timezone
from config import HISTORY_FILE, DATA_DIR
from core.security import ensure_private_dir, secure_write

def add_event(length, strength="Generated"):
    ensure_private_dir(DATA_DIR)
    try: items = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError): items = []
    items.append({"time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                  "length": int(length), "label": str(strength)[:30]})
    secure_write(HISTORY_FILE, json.dumps(items[-100:], indent=2))
def get_history():
    try: return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError): return []
