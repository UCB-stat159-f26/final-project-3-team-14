"""
Tests for shared cross-dataset analysis functions.
"""

import geopandas as gpd
import pandas as pd
from shapely.geometry import Point, box

from scripts.cross_dataset_analysis import assign_zip_codes, summarize_zip_events


def test_assign_zip_codes_excludes_points_outside_berkeley():
    city = gpd.GeoDataFrame(geometry=[box(0, 0, 2, 1)], crs="EPSG:4326")
    zctas = gpd.GeoDataFrame(
        {"ZCTA5": ["11111", "22222"]},
        geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1)],
        crs="EPSG:4326",
    )
    points = gpd.GeoDataFrame(
        {"id": ["A", "B", "outside"]},
        geometry=[Point(0.5, 0.5), Point(1.5, 0.5), Point(3, 0.5)],
        crs="EPSG:4326",
    )

    result = assign_zip_codes(points, city, zctas)

    assert result["id"].tolist() == ["A", "B"]
    assert result["zip_code"].tolist() == ["11111", "22222"]


def test_summarize_zip_events_preserves_zero_event_zips():
    city = gpd.GeoDataFrame(geometry=[box(0, 0, 3, 1)], crs="EPSG:4326")
    zctas = gpd.GeoDataFrame(
        {"ZCTA5": ["11111", "22222", "33333"]},
        geometry=[box(0, 0, 1, 1), box(1, 0, 2, 1), box(2, 0, 3, 1)],
        crs="EPSG:4326",
    )
    calls = pd.DataFrame({"zip_code": ["11111", "11111", "22222"]})
    stops = gpd.GeoDataFrame(
        geometry=[Point(1.5, 0.5)], crs="EPSG:4326"
    )
    collisions = gpd.GeoDataFrame(
        geometry=[Point(0.5, 0.5), Point(1.5, 0.5)], crs="EPSG:4326"
    )

    result = summarize_zip_events(calls, stops, collisions, city, zctas)
    result = result.set_index("zip_code")

    assert result.loc["11111", "calls_count"] == 2
    assert result.loc["22222", "stops_count"] == 1
    assert result.loc["33333", "collisions_count"] == 0
    assert result.loc["11111", "calls_share"] == 2 / 3
    assert result.loc["11111", "calls_rank"] == 1
    assert result.loc["11111", "stops_rank"] == 2.5
