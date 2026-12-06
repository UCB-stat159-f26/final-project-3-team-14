"""
Functions for preparing Berkeley calls-for-service data.
"""

import pandas as pd


PUBLIC_CALL_SOURCES = {
    "911 Call",
    "Telephone",
    "OnLine",
    "Cellular",
    "Voice over Internet Protocol",
}


def prepare_calls_for_service_data(df, start, end):
    """
    Prepare direct public calls for ZIP-level analysis.

    Parameters
    ----------
    df : pd.DataFrame
        Raw calls-for-service data.
    start : str
        Inclusive local start date.
    end : str
        Exclusive local end date.

    Returns
    -------
    pd.DataFrame
        One direct public call per incident with a standardized ZIP code.
    """
    data = df.copy()
    # Filter dates in Berkeley local time rather than in UTC.
    data["CreateDatetime"] = pd.to_datetime(
        data["CreateDatetime"], errors="coerce", utc=True
    ).dt.tz_convert("America/Los_Angeles")
    start_date = pd.Timestamp(start, tz="America/Los_Angeles")
    end_date = pd.Timestamp(end, tz="America/Los_Angeles")
    data = data.loc[
        (data["CreateDatetime"] >= start_date)
        & (data["CreateDatetime"] < end_date)
        & data["City"].eq("BERKELEY")
        & data["Source"].isin(PUBLIC_CALL_SOURCES)
    ].copy()

    # Standardize numeric ZIP codes before joining them to Census ZCTAs.
    data["zip_code"] = (
        pd.to_numeric(data["ZIP Code"], errors="coerce")
        .astype("Int64")
        .astype("string")
        .str.zfill(5)
    )
    data = data.dropna(subset=["zip_code"])

    return data.drop_duplicates("Incident Number").reset_index(drop=True)
