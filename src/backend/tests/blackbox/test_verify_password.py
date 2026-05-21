from __future__ import annotations

import pytest
from participium.core.security import verify_password

PASSWORD_CORRETTA = "correct_password"
PASSWORD_ERRATA = "wrong_password"
HASH_PASSWORD_CORRETTA = (
    "$2b$12$KIXnBbqCXEo4T7PUbYr.DuZDz6ItiDcJz6WYiO7lqlTt2dPns9UNW"
)
PASSWORD_MINIMA = "a"
HASH_PASSWORD_MINIMA = (
    "$2b$12$RbmR2GJuvMkg9zTfX6JSr.ZcZtDkWhM7u4rbQ0nF6l7yG3DPp2B7G"
)
PASSWORD_GENERICA = "password"
HASH_PASSWORD_GENERICA = (
    "$2b$12$FgW5AAPl.6gOB10K.5TkOuXw/XM3Vc8Jj5yHcwqEBKwIiPIwyK9K"
)

@pytest.mark.skip(reason="Disabled.")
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


@pytest.mark.skip(reason="Disabled.")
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