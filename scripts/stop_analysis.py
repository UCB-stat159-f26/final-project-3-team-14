"""
Functions for preparing Berkeley police stop data.
"""

import pandas as pd


def prepare_stop_data(df, start, end):
    """
    Prepare discretionary police stops for spatial analysis.

    Parameters
    ----------
    df : pd.DataFrame
        Raw police stop data with one or more person records per stop.
    start : str
        Inclusive start date.
    end : str
        Exclusive end date.

    Returns
    -------
    pd.DataFrame
        One Berkeley discretionary stop per law-enforcement record ID.
    """
    data = df.copy()
    # Prepare dates and coordinates before filtering Berkeley records.
    data["StopDate"] = pd.to_datetime(
        data["StopDate"], format="%m/%d/%Y", errors="coerce"
    )
    data["Latitude"] = pd.to_numeric(data["Latitude"], errors="coerce")
    data["Longitude"] = pd.to_numeric(data["Longitude"], errors="coerce")
    # Exclude calls for service and information-based stops.
    data["is_discretionary"] = (
        data["CallForService"].eq("N")
        & data["InfoBasedStop"].eq("N")
    )

    data = data.loc[
        (data["StopDate"] >= start)
        & (data["StopDate"] < end)
        & data["City"].eq("BERKELEY")
        & data["is_discretionary"]
    ].copy()
    data = data.dropna(subset=["Latitude", "Longitude"])

    return data.drop_duplicates("LEA_Record_ID").reset_index(drop=True)
