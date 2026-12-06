"""
Tests for calls-for-service data preparation.
"""

import pandas as pd

from scripts.call_for_service_analysis import prepare_calls_for_service_data


def test_prepare_calls_for_service_data_filters_and_standardizes_zip():
    df = pd.DataFrame({
        "Incident Number": ["1", "1", "2", "3", "4", "5", "6"],
        "CreateDatetime": [
            "2024-01-01 10:00:00-08:00",
            "2024-01-01 10:00:00-08:00",
            "2025-12-31 10:00:00-08:00",
            "2026-01-01 10:00:00-08:00",
            "2024-01-01 10:00:00-08:00",
            "2024-01-01 10:00:00-08:00",
            "2024-01-01 10:00:00-08:00",
        ],
        "City": ["BERKELEY", "BERKELEY", "BERKELEY", "BERKELEY", "BERKELEY", "OAKLAND", "BERKELEY"],
        "Source": ["911 Call", "911 Call", "Telephone", "Telephone", "Officer Initiated", "OnLine", "OnLine"],
        "ZIP Code": [94704.0, 94704.0, 94703.0, 94702.0, 94705.0, 94609.0, None],
    })

    result = prepare_calls_for_service_data(
        df, "2024-01-01", "2026-01-01", public_only=True, require_zip=True
    )

    assert result["Incident Number"].tolist() == ["1", "2"]
    assert result["zip_code"].tolist() == ["94704", "94703"]

    all_calls = prepare_calls_for_service_data(df, "2024-01-01", "2026-01-01")

    assert all_calls["Incident Number"].tolist() == ["1", "2", "4", "6"]
    assert all_calls.loc[all_calls["Incident Number"].eq("6"), "zip_code"].isna().all()
