from __future__ import annotations

import pytest
from participium.core.security import hash_password, verify_password

CORRECT_PASSWORD = "correct_password"
WRONG_PASSWORD = "wrong_password"
CORRECT_HASH_PASSWORD = hash_password(CORRECT_PASSWORD)
MINIMUM_PASSWORD = "a"
MINIMUM_HASH_PASSWORD = hash_password(MINIMUM_PASSWORD)
GENERIC_PASSWORD = "password"
GENERIC_HASH_PASSWORD = hash_password(GENERIC_PASSWORD)

@pytest.mark.parametrize(
    "password, password_hash, expected_result",
    [
        pytest.param(
            CORRECT_PASSWORD,
            CORRECT_HASH_PASSWORD,
            True,
        ),
        pytest.param(
            WRONG_PASSWORD,
            CORRECT_HASH_PASSWORD,
            False,
        ),
    ],
)
def test_verify_password(password, password_hash, expected_result):
    assert verify_password(password, password_hash) == expected_result


@pytest.mark.parametrize(
    "password, password_hash, expected_result",
    [
        pytest.param(
            "",
            GENERIC_HASH_PASSWORD,
            False,
        ),
        pytest.param(
            MINIMUM_PASSWORD,
            MINIMUM_HASH_PASSWORD,
            True,
        ),
         pytest.param(
            GENERIC_PASSWORD,
            "",
            False,
        ),
         pytest.param(
            GENERIC_PASSWORD,
            GENERIC_HASH_PASSWORD,
            True,
        ),
    ],
)
def test_verify_password_boundaries(password, password_hash, expected_result):
    assert verify_password(password, password_hash) == expected_result