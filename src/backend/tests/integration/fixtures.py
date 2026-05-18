import pytest

from participium.database import open_connection, close_connection, create_all, get_session, remove_session
import typing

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

@pytest.fixture
def session(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    try:
        yield get_session()
    finally:
        close_connection()
        remove_session()

class TestData:
    __test__ = False
    def __init__(self, data: dict[str, tuple[type, dict[str, typing.Any]]]):
        self.data = data
        self._setup_data = None
    
    def setup_and_commit(self, session):
        self._setup_data = {}
        for item_id in self.data.keys():
            self._setup_data[item_id] = self._setup(session, item_id)
        session.commit()

    def _setup(self, session, item_id):
        model, args = self.data[item_id]
        kwargs = {}
        for k, v in args.items():
            if isinstance(v, str) and v in self._setup_data.keys():
                kwargs[k] = self._setup_data[v]
            elif isinstance(v, str) and v in self.data.keys():
                kwargs[k] = self._setup(session, v)
            else:
                kwargs[k] = v
        obj = model(**kwargs)
        session.add(obj)
        return obj

    def get_by_id(self, id: str) -> None | typing.Any:
        return self._setup_data.get(id, None)