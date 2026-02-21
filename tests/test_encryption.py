from cryptography.fernet import Fernet

from get_ticket.encryption import EncryptedString


def test_fernet_round_trip():
    """Test Fernet encryption round-trip directly."""
    key = Fernet.generate_key()
    f = Fernet(key)
    original = "4111111111111111"
    encrypted = f.encrypt(original.encode()).decode()
    assert encrypted != original
    decrypted = f.decrypt(encrypted.encode()).decode()
    assert decrypted == original


def test_encrypted_string_type_decorator():
    """Test EncryptedString binds/reads correctly."""
    td = EncryptedString()
    original = "sensitive-data"
    bound = td.process_bind_param(original, None)
    assert bound != original
    result = td.process_result_value(bound, None)
    assert result == original


def test_encrypted_string_none():
    td = EncryptedString()
    assert td.process_bind_param(None, None) is None
    assert td.process_result_value(None, None) is None
