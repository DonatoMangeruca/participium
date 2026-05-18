import pytest

from participium.models.category import Category
from participium.models.enums import ReportStatus, Role
from participium.models.report import (
    Report,
    ReportFollower,
    ReportPhoto,
    ReportStatusHistory,
)
from participium.models.user import User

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

def create_category(name="Waste", is_active=True):
    return Category(
        name=name,
        is_active=is_active,
    )


def create_user(
    username="user",
    email="user@mail.com",
    first_name="First",
    last_name="Last",
    password_hash="hash",
    role=Role.CITIZEN,
):
    return User(
        username=username,
        email=email,
        first_name=first_name,
        last_name=last_name,
        password_hash=password_hash,
        role=role,
    )


def create_report(
    reporter_id,
    category_id,
    title="Broken streetlight",
    description="Description",
    latitude=45.0,
    longitude=9.0,
    is_anonymous=False,
    status=ReportStatus.PENDING_APPROVAL,
    rejection_reason=None,
    created_at=None,
    updated_at=None,
):
    report = Report(
        reporter_id=reporter_id,
        category_id=category_id,
        title=title,
        description=description,
        latitude=latitude,
        longitude=longitude,
        is_anonymous=is_anonymous,
        status=status,
        rejection_reason=rejection_reason,
    )

    if created_at is not None:
        report.created_at = created_at

    if updated_at is not None:
        report.updated_at = updated_at

    return report


def create_report_photo(
    report_id,
    file_path="photo.jpg",
    original_filename="photo.jpg",
    content_type="image/jpeg",
):
    return ReportPhoto(
        report_id=report_id,
        file_path=file_path,
        original_filename=original_filename,
        content_type=content_type,
    )


def create_status_entry(
    report_id,
    changed_by_id,
    previous_status=ReportStatus.PENDING_APPROVAL,
    new_status=ReportStatus.RESOLVED,
    note=None,
):
    return ReportStatusHistory(
        report_id=report_id,
        changed_by_id=changed_by_id,
        previous_status=previous_status,
        new_status=new_status,
        note=note,
    )


def create_report_follower(report_id, user_id):
    return ReportFollower(
        report_id=report_id,
        user_id=user_id,
    )