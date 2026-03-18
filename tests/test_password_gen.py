import string
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from password_gen import PasswordOptions, generate_secure_password


def test_generates_requested_length():
    pwd = generate_secure_password(PasswordOptions(length=24))
    assert len(pwd) == 24


def test_raises_when_no_character_type_selected():
    with pytest.raises(ValueError, match="at least one"):
        generate_secure_password(
            PasswordOptions(
                length=12,
                include_upper=False,
                include_lower=False,
                include_digits=False,
                include_symbols=False,
            )
        )


def test_raises_when_length_too_short_for_selected_types():
    with pytest.raises(ValueError, match="too short"):
        generate_secure_password(
            PasswordOptions(
                length=2,
                include_upper=True,
                include_lower=True,
                include_digits=True,
                include_symbols=False,
            )
        )


def test_contains_all_selected_classes():
    pwd = generate_secure_password(PasswordOptions(length=16))
    assert any(c in string.ascii_uppercase for c in pwd)
    assert any(c in string.ascii_lowercase for c in pwd)
    assert any(c in string.digits for c in pwd)
    assert any(c in string.punctuation for c in pwd)


def test_only_digits_when_digits_only():
    pwd = generate_secure_password(
        PasswordOptions(
            length=20,
            include_upper=False,
            include_lower=False,
            include_digits=True,
            include_symbols=False,
        )
    )
    assert all(c in string.digits for c in pwd)
