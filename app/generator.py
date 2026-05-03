import secrets
import string
from enum import Enum


class PasswordType(str, Enum):
    ALEATORIA = "aleatoria"
    ALFANUMERICA = "alfanumerica"
    COMPLEXA = "complexa"
    HEXADECIMAL = "hexadecimal"
    PIN = "pin"


class PasswordGenerator:
    @staticmethod
    def _secure_choice(characters: str, length: int) -> str:
        return "".join(secrets.choice(characters) for _ in range(length))

    @classmethod
    def aleatoria(cls, length: int = 16) -> str:
        allowed = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?"
        return cls._secure_choice(allowed, length)

    @classmethod
    def alfanumerica(cls, length: int = 16) -> str:
        allowed = string.ascii_letters + string.digits
        return cls._secure_choice(allowed, length)

    @classmethod
    def complexa(cls, length: int = 16) -> str:
        allowed = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?"
        password = [secrets.choice(string.ascii_uppercase), secrets.choice(string.ascii_lowercase), secrets.choice(string.digits), secrets.choice("!@#$%^&*()-_=+[]{}|;:,.<>?")]
        password += [secrets.choice(allowed) for _ in range(max(0, length - len(password)))]
        secrets.SystemRandom().shuffle(password)
        return "".join(password)

    @classmethod
    def hexadecimal(cls, length: int = 16) -> str:
        allowed = string.hexdigits.lower()
        return cls._secure_choice(allowed, length)

    @classmethod
    def pin(cls, digits: int = 6) -> str:
        allowed = string.digits
        return cls._secure_choice(allowed, digits)
