import pytest

from participium.database import open_connection, close_connection, create_all, get_session, remove_session
from participium.models.user import User
from participium.models.token import EmailVerificationToken

class TestSession:
    @pytest.fixture(autouse=True)
    def setup_session(self, monkeypatch):
        monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
        open_connection()
        create_all()
        self.session = get_session()
        try:
            yield self.session
        finally:
            close_connection()
            remove_session()