import pytest
from unittest.mock import Mock
from sqlalchemy.orm import Session

@pytest.fixture
def session_mock():
    return Mock(spec=Session)