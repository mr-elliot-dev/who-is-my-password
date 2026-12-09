"""Password entropy estimation (an estimate, not a crack-time promise)."""
import math
import string

def character_pool_size(password):
    pool = 0
    if any(c in string.ascii_lowercase for c in password): pool += 26
    if any(c in string.ascii_uppercase for c in password): pool += 26
    if any(c in string.digits for c in password): pool += 10
    if any(not c.isalnum() for c in password): pool += 32
    return pool

def estimate_entropy(password):
    if not password:
        return 0.0
    pool = character_pool_size(password)
    return len(password) * math.log2(pool) if pool else 0.0
