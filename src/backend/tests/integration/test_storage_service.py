from __future__ import annotations

import pytest
from pathlib import Path
from io import BytesIO
from werkzeug.datastructures import FileStorage
from participium.services.storage_service import LocalFileStorageService, StorageService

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

def test_base_storage_service_simulation():
    service = StorageService()
    file = FileStorage(stream=BytesIO(b""), filename="test.txt")
    result = service.save(file)
    assert result == "simulated-file"
