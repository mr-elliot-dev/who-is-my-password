"""Privacy-preserving local checks for user-supplied personal details."""
from core.analyzer import analyze_password

def audit_password(password, first_name="", last_name="", nickname="", date_of_birth="",
                   family_information="", phone_number=""):
    details = [first_name, last_name, nickname, date_of_birth, family_information, phone_number]
    # Include useful fragments (e.g. phone digits and DOB year) without constructing a guess list.
    terms = []
    for item in details:
        value = str(item or "").strip()
        if len(value) >= 3:
            terms.append(value)
            digits = "".join(c for c in value if c.isdigit())
            if len(digits) >= 4:
                terms.append(digits[-4:])
    return analyze_password(password, terms)
