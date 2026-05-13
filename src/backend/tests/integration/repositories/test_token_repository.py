import pytest
from participium.database import open_connection, create_all, get_session, close_connection

@pytest.fixture
def session():
    pass