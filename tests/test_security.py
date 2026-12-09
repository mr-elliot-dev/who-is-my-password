import json
import pytest
from modules.vault import Vault, VaultError
from core.security import secure_write

def test_vault_encrypts_and_roundtrips(tmp_path, monkeypatch):
    import modules.vault as mod
    monkeypatch.setattr(mod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(mod, "VAULT_FILE", tmp_path / "vault.enc")
    vault = Vault("a-long-master-password")
    vault.add("mail", "user@example.com", "secret-value")
    raw = (tmp_path / "vault.enc").read_text()
    assert "secret-value" not in raw
    reopened = Vault("a-long-master-password")
    assert reopened.get(reopened.list_entries()[0]["id"])["password"] == "secret-value"

def test_wrong_master_password(tmp_path, monkeypatch):
    import modules.vault as mod
    monkeypatch.setattr(mod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(mod, "VAULT_FILE", tmp_path / "vault.enc")
    Vault("a-long-master-password")
    with pytest.raises(VaultError): Vault("another-long-password")
