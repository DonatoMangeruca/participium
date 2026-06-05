from __future__ import annotations

import pytest
from pathlib import Path
from io import BytesIO
from werkzeug.datastructures import FileStorage

from participium.services.storage_service import LocalFileStorageService, StorageService
from participium.config.settings import Settings
from participium.container import AppContainer


@pytest.mark.integration
class TestStorageServiceIntegration:

    @pytest.fixture
    def media_root(self, tmp_path: Path):
        return tmp_path / "media"

    @pytest.fixture
    def service(self, media_root):
        return LocalFileStorageService(media_root)

    def test_local_file_storage_save(self, service, media_root):
        file_content = b"test content"
        file_name = "test.txt"
        file = FileStorage(stream=BytesIO(file_content), filename=file_name)

        saved_name = service.save(file)

        assert saved_name.endswith(file_name)
        assert (media_root / saved_name).exists()
        assert (media_root / saved_name).read_bytes() == file_content

    @pytest.mark.parametrize(
        ["filename", "expected_part", "expected_content"],
        [
            [None, "attachment.bin", b"content with no name"],
            ["../../../etc/passwd", "etc_passwd", b"unsafe content"],
        ],
    )
    def test_local_file_storage_filename_handling(
        self,
        service,
        media_root,
        filename,
        expected_part,
        expected_content,
    ):
        file = FileStorage(
            stream=BytesIO(expected_content),
            filename=filename,
        )

        saved_name = service.save(file)

        assert expected_part in saved_name
        assert ".." not in saved_name
        assert (media_root / saved_name).exists()
        assert (media_root / saved_name).read_bytes() == expected_content

    def test_local_file_storage_init_creates_dir(self, tmp_path: Path):
        media_root = tmp_path / "new_media_dir"

        assert not media_root.exists()

        LocalFileStorageService(media_root)

        assert media_root.exists()

    def test_local_file_storage_multiple_saves_uniqueness(self, service, media_root):
        file_content = b"content"
        file_name = "test.txt"

        file1 = FileStorage(stream=BytesIO(file_content), filename=file_name)
        file2 = FileStorage(stream=BytesIO(file_content), filename=file_name)

        saved_name1 = service.save(file1)
        saved_name2 = service.save(file2)

        assert saved_name1 != saved_name2
        assert (media_root / saved_name1).exists()
        assert (media_root / saved_name2).exists()

    def test_base_storage_service_simulation(self):
        service = StorageService()
        file = FileStorage(stream=BytesIO(b""), filename="test.txt")

        result = service.save(file)

        assert result == "simulated-file"

    def test_storage_service_from_container(self, tmp_path: Path):
        settings = Settings.from_env()
        settings.media_root = tmp_path / "container_media"

        container = AppContainer(settings)
        service = container.storage_service

        assert isinstance(service, LocalFileStorageService)
        assert service.media_root == settings.media_root

        file = FileStorage(
            stream=BytesIO(b"container data"),
            filename="test_container.bin",
        )

        saved_name = service.save(file)

        assert (settings.media_root / saved_name).exists()
        assert (settings.media_root / saved_name).read_bytes() == b"container data"