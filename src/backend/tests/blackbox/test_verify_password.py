from __future__ import annotations

from participium.core.security import verify_password

import pytest

# Valori
PASSWORD_CORRETTA = "correct_password"
PASSWORD_ERRATA = "wrong_password"
PASSWORD_VUOTA = ""

HASH_CORRETTO = "hash_correct_password"
HASH_VUOTO = ""


# Test cases
TC1 = "TC-01_matching_password"
TC2 = "TC-02_non_matching_password"
TC3 = "TC-03_empty_password"
TC4 = "TC-04_empty_password_hash"


@pytest.mark.parametrize(
    "password, password_hash, expected_result",
    [
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_CORRETTO,
            True,
            id=TC1,
        ),
        pytest.param(
            PASSWORD_ERRATA,
            HASH_CORRETTO,
            False,
            id=TC2,
        ),
        pytest.param(
            PASSWORD_VUOTA,
            HASH_CORRETTO,
            False,
            id=TC3,
        ),
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_VUOTO,
            False,
            id=TC4,
        ),
    ],
    indirect=["password_hash"],
)
def test_verify_password(password, password_hash, expected_result):
    assert verify_password(password, password_hash) == expected_result

    
# Boundaries test cases
PASSWORD_VUOTA = ""
PASSWORD_MINIMA = "a"
PASSWORD_CORRETTA = "password"
PASSWORD_ABOVE = "password1"
PASSWORD_BELOW = "passwor"
HASH_VUOTO = ""
HASH_MINIMO = "hash_a"
HASH_CORRETTO = "hash_password"

B1 = "B-01_empty_password"
B2 = "B-02_immediately_above_password"
B3 = "B-03_empty_password_hash"
B4 = "B-04_immediately_above_password_hash"
B5 = "B-05_exact_match"
B6 = "B-06_immediately_above_match"
B7 = "B-07_immediately_below_match"

@pytest.mark.parametrize(
    "password, password_hash, expected_result",
    [
        pytest.param(
            PASSWORD_VUOTA,
            HASH_MINIMO,
            False,
            id=B1,
        ),
        pytest.param(
            PASSWORD_MINIMA,
            HASH_MINIMO,
            True,
            id=B2,
        ),
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_VUOTO,
            False,
            id=B3,
        ),
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_CORRETTO,
            True,
            id=B4,
        ),
        pytest.param(
            PASSWORD_CORRETTA,
            HASH_CORRETTO,
            True,
            id=B5,
        ),
        pytest.param(
            PASSWORD_ABOVE,
            HASH_CORRETTO,
            False,
            id=B6,
        ),
        pytest.param(
            PASSWORD_BELOW,
            HASH_CORRETTO,
            False,
            id=B7,
        ),
    ],
)
def test_verify_password_boundaries(password, password_hash, expected_result):
    assert verify_password(password, password_hash) == expected_result