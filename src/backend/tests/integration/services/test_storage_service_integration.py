from __future__ import annotations

import pytest
from pathlib import Path
from io import BytesIO
from werkzeug.datastructures import FileStorage
from participium.services.storage_service import LocalFileStorageService, StorageService
from participium.config.settings import Settings
from participium.container import AppContainer

@pytest.mark.integration
def test_local_file_storage_save(tmp_path: Path):
    media_root = tmp_path / "media"
    service = LocalFileStorageService(media_root)
    
    file_content = b"test content"
    file_name = "test.txt"
    file = FileStorage(stream=BytesIO(file_content), filename=file_name)
    
    saved_name = service.save(file)
    
    assert saved_name.endswith(file_name)
    assert (media_root / saved_name).exists()
    assert (media_root / saved_name).read_bytes() == file_content

def test_local_file_storage_save_no_filename(tmp_path: Path):
    media_root = tmp_path / "media"
    service = LocalFileStorageService(media_root)
    
    file_content = b"content with no name"
    file = FileStorage(stream=BytesIO(file_content), filename=None)
    
    saved_name = service.save(file)
    
    assert "attachment.bin" in saved_name
    assert (media_root / saved_name).exists()
    assert (media_root / saved_name).read_bytes() == file_content

def test_local_file_storage_save_unsafe_filename(tmp_path: Path):
    media_root = tmp_path / "media"
    service = LocalFileStorageService(media_root)
    
    file_content = b"unsafe content"
    file_name = "../../../etc/passwd"
    file = FileStorage(stream=BytesIO(file_content), filename=file_name)
    
    saved_name = service.save(file)
    
    assert "etc_passwd" in saved_name
    assert ".." not in saved_name
    assert (media_root / saved_name).exists()

def test_local_file_storage_init_creates_dir(tmp_path: Path):
    media_root = tmp_path / "new_media_dir"
    assert not media_root.exists()
    LocalFileStorageService(media_root)
    assert media_root.exists()

def test_local_file_storage_multiple_saves_uniqueness(tmp_path: Path):
    media_root = tmp_path / "media"
    service = LocalFileStorageService(media_root)
    
    file_content = b"content"
    file_name = "test.txt"
    file1 = FileStorage(stream=BytesIO(file_content), filename=file_name)
    file2 = FileStorage(stream=BytesIO(file_content), filename=file_name)
    
    saved_name1 = service.save(file1)
    saved_name2 = service.save(file2)
    
    assert saved_name1 != saved_name2
    assert (media_root / saved_name1).exists()
    assert (media_root / saved_name2).exists()

def test_base_storage_service_simulation():
    service = StorageService()
    file = FileStorage(stream=BytesIO(b""), filename="test.txt")
    result = service.save(file)
    assert result == "simulated-file"

def test_storage_service_from_container(tmp_path: Path):
    """
    Integration test to ensure the storage service is correctly built within the AppContainer.
    """
    settings = Settings.from_env()
    settings.media_root = tmp_path / "container_media"
    container = AppContainer(settings)
    service = container.storage_service
    
    assert isinstance(service, LocalFileStorageService)
    assert service.media_root == settings.media_root
    
    file = FileStorage(stream=BytesIO(b"container data"), filename="test_container.bin")
    saved_name = service.save(file)
    assert (settings.media_root / saved_name).exists()
    assert (settings.media_root / saved_name).read_bytes() == b"container data"
