import requests


def fetch_gdelt_events(city, max_records=10):

    url = (
        "https://api.gdeltproject.org/api/v2/doc/doc"
    )

    params = {
        "query": city,
        "mode": "ArtList",
        "maxrecords": max_records,
        "format": "json"
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    articles = data.get("articles", [])

    return articles