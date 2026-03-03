import hashlib
import secrets
import bcrypt


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt directly (no passlib).
    Pre-hashes with SHA-256 hex digest so the input is always 64 bytes,
    safely within bcrypt's 72-byte limit.
    """
    pwd_bytes = hashlib.sha256(password.encode()).hexdigest().encode()
    return bcrypt.hashpw(pwd_bytes, bcrypt.gensalt()).decode()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password.
    Supports:
    1. New BCRYPT(SHA256(password)) format
    2. Legacy raw SHA-256 hex string (migrated users)
    """
    pwd_bytes = hashlib.sha256(plain_password.encode()).hexdigest().encode()

    # Try new bcrypt format
    try:
        if bcrypt.checkpw(pwd_bytes, hashed_password.encode()):
            return True
    except Exception:
        pass

    # Fallback: legacy SHA-256 (migrated users)
    if pwd_bytes.decode() == hashed_password:
        return True

    return False


def needs_password_upgrade(hashed_password: str) -> bool:
    """Check if a hash is a legacy SHA-256 string (64 hex chars)."""
    return len(hashed_password) == 64 and all(c in "0123456789abcdef" for c in hashed_password)


def generate_reset_token() -> str:
    """Generate a secure random password reset token."""
    return secrets.token_urlsafe(32)
