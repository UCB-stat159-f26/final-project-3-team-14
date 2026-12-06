"""
Tests for police stop data preparation.
"""

import pandas as pd

from scripts.stop_analysis import prepare_stop_data


def test_prepare_stop_data_filters_and_deduplicates_stops():
    df = pd.DataFrame({
        "LEA_Record_ID": ["A", "A", "B", "C", "D"],
        "StopDate": ["01/01/2024", "01/01/2024", "01/02/2024", "01/03/2024", "01/04/2026"],
        "City": ["BERKELEY", "BERKELEY", "BERKELEY", "OAKLAND", "BERKELEY"],
        "CallForService": ["N", "N", "Y", "N", "N"],
        "InfoBasedStop": ["N", "N", "N", "N", "N"],
        "Latitude": [37.87, 37.87, 37.86, 37.85, 37.84],
        "Longitude": [-122.27, -122.27, -122.28, -122.29, -122.30],
    })

    result = prepare_stop_data(df, "2024-01-01", "2026-01-01")

    assert result["LEA_Record_ID"].tolist() == ["A"]
    assert result["is_discretionary"].tolist() == [True]
