import pytest

from participium.database import open_connection, close_connection, create_all, get_session, remove_session
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from participium.models.base import Base

@pytest.fixture
def session(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()
    
class TestSession:
    @pytest.fixture(autouse=True)
    def setup_session(self):
        engine = create_engine("sqlite+pysqlite:///:memory:")
        connection = engine.connect()
        Base.metadata.create_all(bind=connection)
        session_local = scoped_session(session_factory=sessionmaker(
            bind=connection, autoflush=False, expire_on_commit=False
        ))
        self.session = session_local()
        yield
        self.session.close()
        connection.close()
        engine.dispose(close=True)