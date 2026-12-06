"""
Functions for preparing Berkeley police stop data.
"""

import pandas as pd


def prepare_stop_data(
    df, start, end, discretionary_only=False, require_coordinates=False
):
    """
    Prepare Berkeley police stop data for analysis.

    Parameters
    ----------
    df : pd.DataFrame
        Raw police stop data with one or more person records per stop.
    start : str
        Inclusive start date.
    end : str
        Exclusive end date.
    discretionary_only : bool, default=False
        Keep only stops that are neither call-for-service nor information-based.
    require_coordinates : bool, default=False
        Drop records without valid latitude and longitude values.

    Returns
    -------
    pd.DataFrame
        One Berkeley stop per law-enforcement record ID with ``is_discretionary``,
        ``has_citation``, and ``has_custodial_arrest``.

    Notes
    -----
    Use ``discretionary_only=True`` and ``require_coordinates=True`` for the
    ZIP-level cross-dataset analysis. Use ``discretionary_only=True`` and
    ``require_coordinates=False`` for time, arrest, or citation analyses. The
    outcome flags identify whether any person record in the stop has a citation
    or custodial arrest.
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
    ].copy()

    # Aggregate person-level outcomes before retaining one record per stop.
    data["has_citation"] = data.groupby("LEA_Record_ID")[
        "CitationForInfractionOffense"
    ].transform("count").gt(0)
    data["has_custodial_arrest"] = data.groupby("LEA_Record_ID")[
        "CustodialArrestNoWarrantOffense"
    ].transform("count").gt(0)

    if discretionary_only:
        data = data.loc[data["is_discretionary"]].copy()
    if require_coordinates:
        data = data.dropna(subset=["Latitude", "Longitude"])

    return data.drop_duplicates("LEA_Record_ID").reset_index(drop=True)
