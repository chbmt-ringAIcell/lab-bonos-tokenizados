"""Validadores de identificadores. El XSD solo mira la forma; esto mira el dígito de control."""
import re

DTI_ALFABETO = "0123456789BCDFGHJKLMNPQRSTVWXZ"  # 30 símbolos: sin vocales y sin Y
DTI_EXCEPCIONES = {"4H95J0R2X"}  # Bitcoin: está en el registro pero no cumple la cuenta


def digito_isin(base11: str) -> str:
    digitos = "".join(str(int(c, 36)) for c in base11)  # A=10 ... Z=35
    total = 0
    for i, d in enumerate(reversed(digitos)):
        n = int(d) * (2 if i % 2 == 0 else 1)
        total += n // 10 + n % 10
    return str((10 - total % 10) % 10)


def control_dti(base8: str) -> str:
    p = 30
    for c in base8:
        s = (p + DTI_ALFABETO.index(c)) % 30 or 30
        p = (s * 2) % 31
    return DTI_ALFABETO[(31 - p) % 30]


def control_lei(base18: str) -> str:
    n = int("".join(str(int(c, 36)) for c in base18 + "00"))
    return f"{98 - n % 97:02d}"


def isin_ok(s: str) -> bool:
    return bool(re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", s)) and digito_isin(s[:11]) == s[11]


def dti_ok(s: str) -> bool:
    if s in DTI_EXCEPCIONES:
        return True
    forma = re.fullmatch(r"[1-9B-DF-HJ-NP-TV-XZ][0-9B-DF-HJ-NP-TV-XZ]{8}", s)
    return bool(forma) and control_dti(s[:8]) == s[8]


def lei_ok(s: str) -> bool:
    return bool(re.fullmatch(r"[A-Z0-9]{18}[0-9]{2}", s)) and control_lei(s[:18]) == s[18:]