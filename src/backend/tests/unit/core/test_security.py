from __future__ import annotations
import pytest

from participium.core.security import generate_token


pytestmark = pytest.mark.unit


@pytest.mark.skip("not tested")
def test_hash_password():    
    raise NotImplementedError


@pytest.mark.skip("not tested")
def test_verify_password():
    raise NotImplementedError


def test_generate_token_zero_length():
    assert generate_token(0) == ""

def test_generate_token_returns_string():
    token = generate_token()
    assert isinstance(token, str)

def test_generate_tokens_different():
    token1 = generate_token(16)
    token2 = generate_token(16)
    assert token1 != token2
   
def test_generate_token_default():
    token = generate_token()
    assert token != ""





