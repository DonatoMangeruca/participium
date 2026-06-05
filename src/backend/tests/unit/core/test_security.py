from __future__ import annotations

import pytest

from participium.core.security import generate_token


@pytest.mark.unit
class TestSecurity:
    @pytest.mark.skip("not tested")
    def test_hash_password(self):
        raise NotImplementedError

    @pytest.mark.skip("not tested")
    def test_verify_password(self):
        raise NotImplementedError

    def test_generate_token_zero_length(self):
        assert generate_token(0) == ""

    def test_generate_token_returns_string(self):
        token = generate_token()
        assert isinstance(token, str)

    def test_generate_tokens_different(self):
        token1 = generate_token(16)
        token2 = generate_token(16)
        assert token1 != token2

    def test_generate_token_default(self):
        token = generate_token()
        assert token != ""