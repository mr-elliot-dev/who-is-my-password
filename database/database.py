"""Filesystem-backed local data location helpers."""
from config import DATA_DIR
from core.security import ensure_private_dir

def initialize_database():
    ensure_private_dir(DATA_DIR)
    return DATA_DIR
