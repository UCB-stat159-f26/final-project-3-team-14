"""
Functions shared by cross-dataset BPD analyses.
"""

import geopandas as gpd
import pandas as pd


def assign_zip_codes(points, city, zctas):
    """
    Keep Berkeley points and assign their containing Census ZCTA.

    Parameters
    ----------
    points : gpd.GeoDataFrame
        Point records in the same coordinate reference system as the boundaries.
    city : gpd.GeoDataFrame
        City of Berkeley boundary.
    zctas : gpd.GeoDataFrame
        Census ZCTA polygons with a ``ZCTA5`` column.

    Returns
    -------
    gpd.GeoDataFrame
        Point records inside Berkeley with a standardized ``zip_code`` column.
    """
    # Keep only event locations within Berkeley before assigning ZIP codes.
    city_points = gpd.sjoin(
        points,
        city[["geometry"]],
        how="inner",
        predicate="within",
    ).drop(columns="index_right")
    assigned = gpd.sjoin(
        city_points,
        zctas[["ZCTA5", "geometry"]],
        how="inner",
        predicate="within",
    ).drop(columns="index_right")
    assigned["zip_code"] = assigned["ZCTA5"].astype("string")

    return assigned.drop(columns="ZCTA5")


def summarize_zip_events(calls, stops, collisions, city, zctas):
    """
    Create ZIP-level counts, shares, and ranks for the three event types.

    Parameters
    ----------
    calls : pd.DataFrame
        Prepared calls with a ``zip_code`` column.
    stops : gpd.GeoDataFrame
        Prepared discretionary stops with point geometry.
    collisions : gpd.GeoDataFrame
        Prepared collisions with point geometry.
    city : gpd.GeoDataFrame
        City of Berkeley boundary.
    zctas : gpd.GeoDataFrame
        Census ZCTA polygons with a ``ZCTA5`` column.

    Returns
    -------
    gpd.GeoDataFrame
        Clipped ZIP geometry with event counts, shares, and descending ranks.
    """
    # Clip ZCTAs to the Berkeley boundary while retaining ZIPs with zero events.
    city_shape = city.geometry.union_all()
    summary = zctas[["ZCTA5", "geometry"]].copy()
    summary["geometry"] = summary.geometry.intersection(city_shape)
    summary = summary.loc[~summary.geometry.is_empty].copy()
    summary = summary.rename(columns={"ZCTA5": "zip_code"})
    summary["zip_code"] = summary["zip_code"].astype("string")

    assigned_stops = assign_zip_codes(stops, city, zctas)
    assigned_collisions = assign_zip_codes(collisions, city, zctas)

    # Calls provide ZIP codes directly; point datasets are assigned spatially.
    counts = {
        "calls_count": calls["zip_code"].value_counts(),
        "stops_count": assigned_stops["zip_code"].value_counts(),
        "collisions_count": assigned_collisions["zip_code"].value_counts(),
    }
    for column, values in counts.items():
        summary[column] = summary["zip_code"].map(values).fillna(0).astype(int)
        share_column = column.replace("_count", "_share")
        total = summary[column].sum()
        summary[share_column] = summary[column] / total if total else 0.0
        rank_column = column.replace("_count", "_rank")
        summary[rank_column] = summary[share_column].rank(
            method="average", ascending=False
        )

    return gpd.GeoDataFrame(summary, geometry="geometry", crs=zctas.crs)
