import pytest

from scripts.download_data import download_data


class MockResponse:
    def __init__(self, status_code, content=b""):
        self.status_code = status_code
        self.content = content


def test_download_data_writes_file(monkeypatch, tmp_path):
    def mock_get(url, timeout):
        return MockResponse(200, b"column\nvalue\n")

    monkeypatch.setattr("scripts.download_data.requests.get", mock_get)
    filename = tmp_path / "data.csv"

    returned_filename = download_data("https://example.com/data.csv", filename)

    assert returned_filename == filename
    assert filename.read_bytes() == b"column\nvalue\n"


def test_download_data_skips_existing_file(tmp_path):
    filename = tmp_path / "data.csv"
    filename.write_text("existing data\n")

    returned_filename = download_data("https://example.com/data.csv", filename)

    assert returned_filename == filename
    assert filename.read_text() == "existing data\n"


def test_download_data_reports_http_error(monkeypatch, tmp_path):
    monkeypatch.setattr(
        "scripts.download_data.requests.get",
        lambda url, timeout: MockResponse(404),
    )
    filename = tmp_path / "missing.csv"

    with pytest.raises(ValueError, match="Could not retrieve data"):
        download_data("https://example.com/missing.csv", filename)