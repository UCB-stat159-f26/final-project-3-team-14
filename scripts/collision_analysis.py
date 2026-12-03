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

def summarize_collision_locations(df):
    """Summarize collision frequency and injury proportions by location.

    Parameters
    ----------
    df : pd.DataFrame
        Prepared collision data with injury indicators.

    Returns
    -------
    pd.DataFrame
        Collision counts, injury proportions, and mean coordinates
        for each accident location.
    """
    summary = df.groupby("Accident Location").agg(
        total_collisions=("injury_flag", "size"),
        known_severity=("injury_flag", "count"),
        injury_collisions=("injury_flag", "sum"),
        x=("x", "mean"),
        y=("y", "mean"),
    )

    summary["injury_proportion"] = (
        summary["injury_collisions"]
        / summary["known_severity"].replace(0, pd.NA)
    )

    return summary.sort_values(
        "total_collisions", ascending=False
    ).reset_index()
