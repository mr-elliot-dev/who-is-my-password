"""Encrypted local vault using scrypt key derivation and Fernet authenticated encryption."""
import base64, json, os
from datetime import datetime, timezone
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from config import VAULT_FILE, DATA_DIR
from core.security import ensure_private_dir, secure_write

class VaultError(Exception): pass

def _derive(master_password, salt):
    if not isinstance(master_password, str) or len(master_password) < 12:
        raise VaultError("Master password must be at least 12 characters.")
    kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
    return base64.urlsafe_b64encode(kdf.derive(master_password.encode("utf-8")))

class Vault:
    def __init__(self, master_password):
        self.master_password = master_password
        self.data = {"entries": []}
        self.salt = None
        self._load_or_create()

    def _load_or_create(self):
        ensure_private_dir(DATA_DIR)
        if not VAULT_FILE.exists():
            self.salt = os.urandom(16)
            self._save()
            return
        try:
            raw = json.loads(VAULT_FILE.read_text(encoding="utf-8"))
            self.salt = base64.b64decode(raw["salt"])
            key = _derive(self.master_password, self.salt)
            plain = Fernet(key).decrypt(raw["token"].encode())
            self.data = json.loads(plain.decode("utf-8"))
        except InvalidToken as exc:
            raise VaultError("Incorrect master password or damaged vault.") from exc
        except (KeyError, ValueError, OSError, TypeError) as exc:
            raise VaultError("Vault file is invalid or damaged.") from exc

    def _save(self):
        key = _derive(self.master_password, self.salt)
        token = Fernet(key).encrypt(json.dumps(self.data).encode("utf-8")).decode()
        payload = {"version": 1, "salt": base64.b64encode(self.salt).decode(), "token": token}
        secure_write(VAULT_FILE, json.dumps(payload))

    def add(self, label, username, password, notes=""):
        if not label.strip() or not password:
            raise VaultError("A label and password are required.")
        self.data["entries"].append({"id": os.urandom(8).hex(), "label": label[:100],
            "username": username[:200], "password": password, "notes": notes[:1000],
            "created": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        self._save()

    def list_entries(self):
        return [{"id": x["id"], "label": x["label"], "username": x["username"], "created": x["created"]}
                for x in self.data["entries"]]

    def get(self, entry_id):
        for entry in self.data["entries"]:
            if entry["id"] == entry_id: return dict(entry)
        raise VaultError("Entry not found.")

    def delete(self, entry_id):
        before = len(self.data["entries"])
        self.data["entries"] = [x for x in self.data["entries"] if x["id"] != entry_id]
        if len(self.data["entries"]) == before: raise VaultError("Entry not found.")
        self._save()
