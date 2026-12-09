"""Terminal input helpers."""
from getpass import getpass

def secret_input(prompt="Password: "):
    return getpass(prompt)
