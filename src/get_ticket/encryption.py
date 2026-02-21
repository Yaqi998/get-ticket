from cryptography.fernet import Fernet
from sqlalchemy import String, TypeDecorator

from get_ticket.config import settings


def get_fernet() -> Fernet:
    return Fernet(settings.FERNET_KEY.encode())


class EncryptedString(TypeDecorator):
    """Transparently encrypts/decrypts string values at the ORM level."""

    impl = String
    cache_ok = True

    def process_bind_param(self, value: str | None, dialect) -> str | None:
        if value is None:
            return None
        return get_fernet().encrypt(value.encode()).decode()

    def process_result_value(self, value: str | None, dialect) -> str | None:
        if value is None:
            return None
        return get_fernet().decrypt(value.encode()).decode()
