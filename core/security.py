"""Small security helpers."""
import os
from pathlib import Path

def ensure_private_dir(path):
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True, mode=0o700)
    try: os.chmod(path, 0o700)
    except OSError: pass
    return path

def secure_write(path, data):
    path = Path(path)
    ensure_private_dir(path.parent)
    temp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
        try: os.chmod(path, 0o600)
        except OSError: pass
    finally:
        if temp.exists(): temp.unlink()
