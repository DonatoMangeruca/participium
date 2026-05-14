import pytest

from participium.database import open_connection, close_connection, create_all, get_session, remove_session
    
class TestSession:
    @pytest.fixture(autouse=True)
    def setup_session(self, monkeypatch):
        monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
        open_connection()
        create_all()
        self.session = get_session()
        try:
            yield
        finally:
            close_connection()
            remove_session()