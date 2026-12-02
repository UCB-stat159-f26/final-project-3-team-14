import os

import requests


def download_data(url, filename):
    """
    Download a data file unless a local copy already exists.

    Parameters:
    url : Public URL for the data file.
    filename : Local path where the data file will be saved.

    Returns:
    The local filename.

    Raises:
    ValueError: If the data file cannot be retrieved from the URL.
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
