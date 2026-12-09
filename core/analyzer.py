"""Local password quality analysis; never sends data over a network."""
import re
from core.entropy import estimate_entropy

COMMON = {
    "password", "password123", "12345678", "qwerty123", "admin123",
    "letmein", "welcome123", "iloveyou", "changeme", "passw0rd",
}
SEQUENCES = ("abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl", "zxcvbnm")

def analyze_password(password, personal_terms=None):
    if not isinstance(password, str):
        raise TypeError("Password must be text.")
    terms = [str(x).casefold() for x in (personal_terms or []) if x and len(str(x)) >= 3]
    lower = password.casefold()
    findings = []
    common_match = lower in COMMON
    if len(password) < 12: findings.append("Use at least 12 characters; 16+ is preferable.")
    if not any(c.islower() for c in password): findings.append("Add lowercase letters.")
    if not any(c.isupper() for c in password): findings.append("Add uppercase letters.")
    if not any(c.isdigit() for c in password): findings.append("Add numbers.")
    if not any(not c.isalnum() for c in password): findings.append("Add symbols.")
    if common_match: findings.append("This matches a commonly used weak password.")
    if re.search(r"(.)\1{2,}", password): findings.append("Contains a character repeated 3 or more times.")
    sequence_pattern = r"(012|123|234|345|456|567|678|789|abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)"
    if any(seq in lower or seq[::-1] in lower for seq in SEQUENCES) or re.search(sequence_pattern, lower):
        findings.append("Contains a predictable keyboard/alphabet/number sequence.")
    exposed = [term for term in terms if term in lower]
    if exposed: findings.append("Contains information matching personal details; avoid names, dates, or phone fragments.")
    entropy = estimate_entropy(password)
    if common_match or len(password) < 8:
        strength = "Weak"
    elif len(password) >= 16 and entropy >= 90 and not findings:
        strength = "Very strong"
    elif len(password) >= 12 and entropy >= 60 and len(findings) <= 2:
        strength = "Strong"
    elif len(password) >= 8 and entropy >= 35:
        strength = "Moderate"
    else:
        strength = "Weak"
    return {"length": len(password), "entropy_bits": round(entropy, 1),
            "strength": strength, "findings": findings, "personal_match": bool(exposed)}
