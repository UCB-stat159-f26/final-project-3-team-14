import os
from pathlib import Path

import geopandas as gpd
import requests


CITY_URL = (
    "https://tigerweb.geo.census.gov/arcgis/rest/services/"
    "TIGERweb/tigerWMS_Census2020/MapServer/26/query"
)
ZCTA_URL = (
    "https://tigerweb.geo.census.gov/arcgis/rest/services/"
    "TIGERweb/PUMA_TAD_TAZ_UGA_ZCTA/MapServer/1/query"
)


def download_data(url, filename):
    """
    Download a data file unless a local copy already exists.

    Parameters
    ----------
    url : str
        Public URL of the data file.
    filename : str or pathlib.Path
        Local path where the file will be saved.

    Returns
    -------
    str or pathlib.Path
        Path to the existing or downloaded file.

    Raises
    ------
    ValueError
        If the data file cannot be retrieved.
    """
    if os.path.exists(filename):
        print(f"Skipped existing {filename}")
        return filename

    try:
        response = requests.get(url, timeout=30)
    except requests.RequestException:
        raise ValueError(f"Could not retrieve data from {url}.")

    if response.status_code != 200:
        raise ValueError(f"Could not retrieve data from {url}.")

    with open(filename, "wb") as file:
        file.write(response.content)

    print(f"Downloaded {filename}")
    return filename


def _request_geojson(url, params):
    """
    Request GeoJSON from a Census TIGERweb layer.

    Parameters
    ----------
    url : str
        URL of the TIGERweb query endpoint.
    params : dict
        Query parameters for the request.

    Returns
    -------
    gpd.GeoDataFrame
        Geographic features in EPSG:4326.
    """
    response = requests.get(url, params=params, timeout=30)
    if response.status_code != 200:
        raise ValueError(f"Could not retrieve boundary data from {url}.")

    data = response.json()
    return gpd.GeoDataFrame.from_features(data["features"], crs="EPSG:4326")


def download_berkeley_boundaries(city_path, zcta_path):
    """
    Download fixed Census boundary snapshots for Berkeley spatial analysis.

    Parameters
    ----------
    city_path : str or pathlib.Path
        Local GeoJSON path for the City of Berkeley boundary.
    zcta_path : str or pathlib.Path
        Local GeoJSON path for ZCTAs intersecting Berkeley.

    Returns
    -------
    tuple[gpd.GeoDataFrame, gpd.GeoDataFrame]
        City of Berkeley and intersecting 2020 Census ZCTA boundaries.
    """
    city_path = Path(city_path)
    zcta_path = Path(zcta_path)

    # Reuse the fixed local snapshots after their first download.
    if city_path.exists() and zcta_path.exists():
        return gpd.read_file(city_path), gpd.read_file(zcta_path)

    city = _request_geojson(
        CITY_URL,
        {
            "where": "GEOID = '0606000'",
            "outFields": "GEOID,NAME",
            "returnGeometry": "true",
            "outSR": "4326",
            "f": "geojson",
        },
    )
    xmin, ymin, xmax, ymax = city.total_bounds
    zctas = _request_geojson(
        ZCTA_URL,
        {
            "where": "1=1",
            "geometry": f"{xmin},{ymin},{xmax},{ymax}",
            "geometryType": "esriGeometryEnvelope",
            "inSR": "4326",
            "spatialRel": "esriSpatialRelIntersects",
            "outFields": "ZCTA5,GEOID,NAME",
            "returnGeometry": "true",
            "outSR": "4326",
            "f": "geojson",
        },
    )
    # Keep only ZCTAs that intersect the City of Berkeley.
    city_shape = city.geometry.union_all()
    zctas = zctas.loc[zctas.geometry.intersects(city_shape)].copy()

    city.to_file(city_path, driver="GeoJSON")
    zctas.to_file(zcta_path, driver="GeoJSON")

    return city, zctas
