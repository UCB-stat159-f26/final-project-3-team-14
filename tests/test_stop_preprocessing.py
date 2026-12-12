"""
Tests for police stop data preparation.
"""

import pandas as pd

from scripts.stop_preprocessing import prepare_stop_data


def test_prepare_stop_data_filters_and_deduplicates_stops():
    df = pd.DataFrame({
        "LEA_Record_ID": ["A", "A", "B", "C", "D", "E"],
        "StopDate": ["01/01/2024", "01/01/2024", "01/02/2024", "01/03/2024", "01/04/2026", "01/05/2024"],
        "City": ["BERKELEY", "BERKELEY", "BERKELEY", "OAKLAND", "BERKELEY", "BERKELEY"],
        "CallForService": ["N", "N", "Y", "N", "N", "N"],
        "InfoBasedStop": ["N", "N", "N", "N", "N", "N"],
        "Latitude": [37.87, 37.87, 37.86, 37.85, 37.84, None],
        "Longitude": [-122.27, -122.27, -122.28, -122.29, -122.30, None],
        "CitationForInfractionOffense": [None, "VC 22450", None, None, None, None],
        "CustodialArrestNoWarrantOffense": [None, "PC 484", None, None, None, None],
    })

    result = prepare_stop_data(
        df, "2024-01-01", "2026-01-01",
        discretionary_only=True, require_coordinates=True
    )

    assert result["LEA_Record_ID"].tolist() == ["A"]
    assert result["is_discretionary"].tolist() == [True]
    assert result["has_citation"].tolist() == [True]
    assert result["has_custodial_arrest"].tolist() == [True]

    discretionary_stops = prepare_stop_data(
        df, "2024-01-01", "2026-01-01", discretionary_only=True
    )

    assert discretionary_stops["LEA_Record_ID"].tolist() == ["A", "E"]
    assert discretionary_stops["has_citation"].tolist() == [True, False]
