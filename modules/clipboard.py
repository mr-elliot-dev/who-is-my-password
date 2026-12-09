"""Optional clipboard integration."""
def copy_text(value):
    try:
        import pyperclip
        pyperclip.copy(value)
        return True, "Copied to clipboard."
    except Exception as exc:
        return False, f"Clipboard unavailable: {exc}. Install xclip or xsel and try again."
