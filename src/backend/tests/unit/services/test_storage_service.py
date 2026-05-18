from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from participium.services.storage_service import LocalFileStorageService, StorageService


def test_storage_service_save_returns_simulated_name():
	service = StorageService()
	uploaded_file = Mock()

	result = service.save(uploaded_file)

	assert result == "simulated-file"


def test_local_file_storage_service_creates_media_root(tmp_path):
	media_root = tmp_path / "media"

	LocalFileStorageService(media_root)

	assert media_root.exists()


def test_local_file_storage_service_save_uses_uuid_and_secure_filename(tmp_path):
	media_root = tmp_path / "media"
	service = LocalFileStorageService(media_root)
	uploaded_file = Mock()
	uploaded_file.filename = "photo.png"

	with patch(
		"participium.services.storage_service.uuid4",
		return_value=SimpleNamespace(hex="abc123"),
	):
		result = service.save(uploaded_file)

	expected_name = "abc123_photo.png"
	expected_path = Path(media_root / expected_name)

	uploaded_file.save.assert_called_once_with(expected_path)
	assert result == expected_name


def test_local_file_storage_service_save_uses_fallback_filename(tmp_path):
	media_root = tmp_path / "media"
	service = LocalFileStorageService(media_root)
	uploaded_file = Mock()
	uploaded_file.filename = None

	with patch(
		"participium.services.storage_service.uuid4",
		return_value=SimpleNamespace(hex="def456"),
	):
		result = service.save(uploaded_file)

	expected_name = "def456_attachment.bin"
	expected_path = Path(media_root / expected_name)

	uploaded_file.save.assert_called_once_with(expected_path)
	assert result == expected_name
