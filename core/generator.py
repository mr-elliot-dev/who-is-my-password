"""Cryptographically secure password generation."""
import secrets
import string
from config import MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH, SPECIAL_CHARS

SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "special": SPECIAL_CHARS,
}

def generate_password(length=16, uppercase=True, lowercase=True, numbers=True, special=True):
    if not isinstance(length, int) or isinstance(length, bool) or not MIN_PASSWORD_LENGTH <= length <= MAX_PASSWORD_LENGTH:
        raise ValueError(f"Length must be between {MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH}.")
    selected = [chars for key, chars in SETS.items() if {
        "uppercase": uppercase, "lowercase": lowercase,
        "numbers": numbers, "special": special
    }[key]]
    if not selected:
        raise ValueError("Select at least one character group.")
    if length < len(selected):
        raise ValueError("Length is too short for the selected character groups.")
    password = [secrets.choice(group) for group in selected]
    alphabet = "".join(selected)
    password.extend(secrets.choice(alphabet) for _ in range(length - len(password)))
    secrets.SystemRandom().shuffle(password)
    return "".join(password)

def generate_multiple(count=5, **kwargs):
    if not isinstance(count, int) or isinstance(count, bool) or not 1 <= count <= 100:
        raise ValueError("Count must be between 1 and 100.")
    return [generate_password(**kwargs) for _ in range(count)]
