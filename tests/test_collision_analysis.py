import pandas as pd

from scripts.collision_analysis import prepare_collision_data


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

    assert result["injury_flag"].iloc[:5].tolist() == [0, 1, 1, 1, 1]
    assert result["severe_injury_flag"].iloc[:5].tolist() == [0, 0, 0, 1, 1]
    assert pd.isna(result["injury_flag"].iloc[5])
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
