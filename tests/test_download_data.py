import geopandas as gpd
import pytest
from shapely.geometry import box

from scripts.download_data import download_berkeley_boundaries, download_data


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


def test_download_berkeley_boundaries_reads_cached_files(monkeypatch, tmp_path):
    city_path = tmp_path / "city.geojson"
    zcta_path = tmp_path / "zctas.geojson"
    city = gpd.GeoDataFrame(
        {"GEOID": ["0606000"]}, geometry=[box(0, 0, 2, 1)], crs="EPSG:4326"
    )
    zctas = gpd.GeoDataFrame(
        {"ZCTA5": ["11111", "22222"]},
        geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1)],
        crs="EPSG:4326",
    )
    city.to_file(city_path, driver="GeoJSON")
    zctas.to_file(zcta_path, driver="GeoJSON")

    monkeypatch.setattr(
        "scripts.download_data.requests.get",
        lambda *args, **kwargs: pytest.fail("Unexpected boundary download"),
    )
    cached_city, cached_zctas = download_berkeley_boundaries(city_path, zcta_path)

    assert cached_city["GEOID"].tolist() == ["0606000"]
    assert cached_zctas["ZCTA5"].tolist() == ["11111", "22222"]
