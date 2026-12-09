from rich.panel import Panel
from rich.text import Text
from config import APP_NAME, VERSION

def show_banner(console):
    art = Text()
    art.append("WHO IS MY PASSWORD?\n", style="bold bright_cyan")
    art.append("LOCAL PASSWORD SECURITY TOOLKIT", style="bold white")
    console.print(Panel(art, subtitle=f"Kali Linux • v{VERSION}", border_style="bright_blue"))
