import pytest

from participium import create_app
from participium.database import get_session, close_connection

from participium.config.settings import Settings

import os

from participium.database import get_session, close_connection, open_connection, create_all
from participium.database.seed import seed_demo_data, seed_reference_data

@pytest.fixture
def application(tmp_path):
    db_path = tmp_path / "test.db"
    database_url = f"sqlite:///{db_path.as_posix()}"
    os.environ["DATABASE_URL"] = database_url
    os.environ["AUTO_INIT_DB"] = "true"
    
    settings = Settings.from_env()
    settings.media_root = tmp_path / "media"
    settings.media_root.mkdir(parents=True, exist_ok=True)
    settings.auto_init_db = True
    settings.bootstrap_demo_data = True
    settings.bootstrap_reference_data = True
    
    # Manually open connection and create schema
    open_connection()
    create_all()
    seed_reference_data(get_session())
    seed_demo_data(get_session(), settings.media_root)
    
    # We must NOT let create_app open connection again if we want to be sure,
    # but create_app calls open_connection. 
    # Since open_connection closes the previous one, it might wipe the DB if it's :memory:.
    # But here it's a file, so it should be fine.
    
    application = create_app(settings)
    application.config.update(TESTING=True)
    return application

@pytest.fixture
def session(application):
    with application.app_context():
        try: yield get_session()
        finally: 
            # SessionLocal.remove() is better than close_connection() here
            from participium.database import remove_session
            remove_session()

@pytest.fixture
def client(application):
    return application.test_client()