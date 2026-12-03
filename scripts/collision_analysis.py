"""Functions for analyzing Berkeley traffic collision data."""

import pandas as pd


def prepare_collision_data(df, start="2024-01-01", end="2026-01-01"):
    """Filter collisions by local date and create injury indicators.

    Parameters
    ----------
    df : pd.DataFrame
        Raw collision data.
    start : str
        Inclusive start date.
    end : str
        Exclusive end date.

    Returns
    -------
    pd.DataFrame
        Collision records with injury and severe injury indicators.
    """
    data = df.copy()
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data = data.loc[
        (data["Date"] >= start) & (data["Date"] < end)
    ].copy()

    injury_map = {
        "No Injury": 0,
        "Possible Injury": 1,
        "Minor Injury": 1,
        "Serious Injury": 1,
        "Fatal": 1,
    }

    severe_map = {
        "No Injury": 0,
        "Possible Injury": 0,
        "Minor Injury": 0,
        "Serious Injury": 1,
        "Fatal": 1,
    }

    data["injury_flag"] = (
        data["Injury Severity"].map(injury_map).astype("Int64")
    )
    data["severe_injury_flag"] = (
        data["Injury Severity"].map(severe_map).astype("Int64")
    )

    return data
