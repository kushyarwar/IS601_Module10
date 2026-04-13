"""
Unit tests — no database required.
Tests cover password hashing utilities and Pydantic schema validation.
"""
import pytest
from pydantic import ValidationError

from app.auth import hash_password, verify_password
from app.schemas import UserCreate, UserRead


# ── Password hashing ────────────────────────────────────────────────────────

def test_hash_password_returns_string():
    assert isinstance(hash_password("secret123"), str)


def test_hash_is_not_plaintext():
    assert hash_password("secret123") != "secret123"


def test_verify_correct_password():
    hashed = hash_password("mypassword")
    assert verify_password("mypassword", hashed) is True


def test_verify_wrong_password():
    hashed = hash_password("mypassword")
    assert verify_password("wrongpassword", hashed) is False


def test_same_password_produces_different_hashes():
    # bcrypt uses a random salt each time
    h1 = hash_password("samepassword")
    h2 = hash_password("samepassword")
    assert h1 != h2


def test_hash_is_bcrypt_format():
    hashed = hash_password("test")
    assert hashed.startswith("$2b$")


# ── UserCreate schema ────────────────────────────────────────────────────────

def test_user_create_valid():
    user = UserCreate(username="alice", email="alice@example.com", password="secret")
    assert user.username == "alice"
    assert user.email == "alice@example.com"
    assert user.password == "secret"


def test_user_create_invalid_email():
    with pytest.raises(ValidationError):
        UserCreate(username="alice", email="not-an-email", password="secret")


def test_user_create_missing_password():
    with pytest.raises(ValidationError):
        UserCreate(username="alice", email="alice@example.com")


def test_user_create_missing_username():
    with pytest.raises(ValidationError):
        UserCreate(email="alice@example.com", password="secret")


def test_user_create_missing_email():
    with pytest.raises(ValidationError):
        UserCreate(username="alice", password="secret")


# ── UserRead schema ──────────────────────────────────────────────────────────

def test_user_read_has_no_password_field():
    fields = set(UserRead.model_fields.keys())
    assert "password" not in fields
    assert "password_hash" not in fields


def test_user_read_has_required_fields():
    fields = set(UserRead.model_fields.keys())
    assert {"id", "username", "email"}.issubset(fields)
