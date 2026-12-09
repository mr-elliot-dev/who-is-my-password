"""Input validation helpers."""
def ask_int(prompt, minimum, maximum, input_fn=input):
    raw = input_fn(prompt).strip()
    try: value = int(raw)
    except ValueError as exc: raise ValueError("Please enter a whole number.") from exc
    if not minimum <= value <= maximum: raise ValueError(f"Enter a value from {minimum} to {maximum}.")
    return value
