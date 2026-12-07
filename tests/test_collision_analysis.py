"""
Tests for collision data preparation and location summaries.
"""

import pandas as pd

from scripts.collision_analysis import (
    prepare_collision_data,
    summarize_collision_locations,
    summarize_collision_temporal,
)


# Tests for data preparation

def test_prepare_collision_data_filters_dates():
    df = pd.DataFrame({
        "Date": [
            "2023-12-31",
            "2024-01-01",
            "2025-12-31",
            "2026-01-01",
        ],
        "Injury Severity": ["No Injury"] * 4,
    })

    result = prepare_collision_data(df)

    # The start date is inclusive and the end date is exclusive.
    assert len(result) == 2
    assert result["Date"].min() == pd.Timestamp("2024-01-01")
    assert result["Date"].max() == pd.Timestamp("2025-12-31")


def test_prepare_collision_data_injury_flags():
    df = pd.DataFrame({
        "Date": ["2024-06-01"] * 6,
        "Injury Severity": [
            "No Injury",
            "Possible Injury",
            "Minor Injury",
            "Serious Injury",
            "Fatal",
            "Unspecified Injury",
        ],
    })

    result = prepare_collision_data(df)

    assert result["injury_flag"].tolist() == [0, 1, 1, 1, 1, 1]
    assert result["severe_injury_flag"].iloc[:5].tolist() == [0, 0, 0, 1, 1]

    # Unspecified Injury indicates injury with unknown severity.
    assert result["injury_flag"].iloc[5] == 1
    assert pd.isna(result["severe_injury_flag"].iloc[5])


def test_prepare_collision_data_preserves_input():
    df = pd.DataFrame({
        "Date": ["2024-06-01"],
        "Injury Severity": ["Minor Injury"],
    })

    original = df.copy(deep=True)
    prepare_collision_data(df)

    pd.testing.assert_frame_equal(df, original)


def test_prepare_collision_data_custom_period():
    df = pd.DataFrame({
        "Date": ["2024-06-01", "2025-06-01"],
        "Injury Severity": ["No Injury", "Minor Injury"],
    })

    result = prepare_collision_data(
        df, start="2025-01-01", end="2026-01-01"
    )

    assert len(result) == 1
    assert result["injury_flag"].iloc[0] == 1


# Tests for location-level summaries

def test_summarize_collision_locations_counts():
    df = pd.DataFrame({
        "Accident Location": ["A", "A", "A", "B"],
        "injury_flag": pd.array([1, 0, 1, 0], dtype="Int64"),
        "x": [10, 10, 10, 20],
        "y": [30, 30, 30, 40],
    })

    result = summarize_collision_locations(df)
    result = result.set_index("Accident Location")

    assert len(result) == 2
    assert result.loc["A", "total_collisions"] == 3
    assert result.loc["A", "known_injury_status"] == 3
    assert result.loc["A", "injury_collisions"] == 2
    assert result.loc["A", "injury_proportion"] == 2 / 3
    assert result.loc["B", "injury_proportion"] == 0


def test_summarize_collision_locations_missing_injury_status():
    df = pd.DataFrame({
        "Accident Location": ["A", "A", "B"],
        "injury_flag": pd.array([1, pd.NA, pd.NA], dtype="Int64"),
        "x": [10, 10, 20],
        "y": [30, 30, 40],
    })

    result = summarize_collision_locations(df)
    result = result.set_index("Accident Location")

    # Unknown injury status contributes to the total count but not the proportion.
    assert result.loc["A", "total_collisions"] == 2
    assert result.loc["A", "known_injury_status"] == 1
    assert result.loc["A", "injury_proportion"] == 1

    # The proportion is undefined when all injury status values are missing.
    assert result.loc["B", "known_injury_status"] == 0
    assert pd.isna(result.loc["B", "injury_proportion"])


def test_summarize_collision_locations_coordinates():
    df = pd.DataFrame({
        "Accident Location": ["A", "A"],
        "injury_flag": [1, 0],
        "x": [10, 20],
        "y": [30, 40],
    })

    result = summarize_collision_locations(df)

    assert result["x"].iloc[0] == 15
    assert result["y"].iloc[0] == 35

# Tests for temporal summaries

def test_summarize_collision_temporal_hourly():
    df = pd.DataFrame({
        "hour": [8, 8, 8, 17, 17],
        "injury_flag": pd.array(
            [1, 0, 1, 0, 1], dtype="Int64"
        ),
    })

    result = summarize_collision_temporal(df, "hour")
    result = result.set_index("hour")

    assert len(result) == 2
    assert result.loc[8, "total_collisions"] == 3
    assert result.loc[8, "injury_collisions"] == 2
    assert result.loc[8, "injury_proportion"] == 2 / 3
    assert result.loc[17, "injury_proportion"] == 0.5

def test_summarize_collision_temporal_multiple_groups():
    df = pd.DataFrame({
        "day_of_week": [
            "Monday", "Monday", "Tuesday", "Tuesday"
        ],
        "hour": [8, 8, 8, 17],
        "injury_flag": [1, 0, 1, 0],
    })

    result = summarize_collision_temporal(
        df, ["day_of_week", "hour"]
    )

    result = result.set_index(["day_of_week", "hour"])

    assert len(result) == 3
    assert result.loc[("Monday", 8), "total_collisions"] == 2
    assert result.loc[("Monday", 8), "injury_proportion"] == 0.5
    assert result.loc[("Tuesday", 8), "injury_proportion"] == 1

def test_summarize_collision_temporal_missing_injury_status():
    df = pd.DataFrame({
        "hour": [8, 8, 17],
        "injury_flag": pd.array(
            [1, pd.NA, pd.NA], dtype="Int64"
        ),
    })

    result = summarize_collision_temporal(df, "hour")
    result = result.set_index("hour")

    assert result.loc[8, "total_collisions"] == 2
    assert result.loc[8, "known_injury_status"] == 1
    assert result.loc[8, "injury_proportion"] == 1

    assert result.loc[17, "known_injury_status"] == 0
    assert pd.isna(result.loc[17, "injury_proportion"])