from __future__ import annotations

import pytest
from participium.core.security import hash_password, verify_password

PASSWORD_CORRETTA = "correct_password"
PASSWORD_ERRATA = "wrong_password"
HASH_PASSWORD_CORRETTA = hash_password(PASSWORD_CORRETTA)
PASSWORD_MINIMA = "a"
HASH_PASSWORD_MINIMA = hash_password(PASSWORD_MINIMA)
PASSWORD_GENERICA = "password"
HASH_PASSWORD_GENERICA = hash_password(PASSWORD_GENERICA)

@pytest.mark.parametrize(
    "password, password_hash, expected_result",
    [
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_PASSWORD_CORRETTA,
            True,
        ),
        pytest.param(
            PASSWORD_ERRATA,
            HASH_PASSWORD_CORRETTA,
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
            HASH_PASSWORD_GENERICA,
            False,
        ),
        pytest.param(
            PASSWORD_MINIMA,
            HASH_PASSWORD_MINIMA,
            True,
        ),
         pytest.param(
            PASSWORD_GENERICA,
            "",
            False,
        ),
         pytest.param(
            PASSWORD_GENERICA,
            HASH_PASSWORD_GENERICA,
            True,
        ),
    ],
)
def test_verify_password_boundaries(password, password_hash, expected_result):
    assert verify_password(password, password_hash) == expected_result