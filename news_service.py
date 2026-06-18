import requests
from config import NEWS_API_KEY


def fetch_city_news(city, page_size=10):
    """
    Fetch recent news headlines for a city.
    Returns a list of headline strings.
    """

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": city,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(url, params=params, timeout=10)

    response.raise_for_status()

    data = response.json()

    articles = data.get("articles", [])

    headlines = []

    for article in articles:
        title = article.get("title")

        if title:
            headlines.append(title)

    return headlines