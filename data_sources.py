from news_service import fetch_city_news
from rss_service import fetch_rss_headlines


def get_city_data(city):
    """
    Collect headlines from all available sources.

    Current Sources:
    - NewsAPI
    - RSS

    Future Sources:
    - Google Trends
    - GDELT
    """

    all_headlines = []

    # NewsAPI
    try:
        news_headlines = fetch_city_news(city)
        all_headlines.extend(news_headlines)
    except Exception as e:
        print(f"NewsAPI Error: {e}")

    # RSS
    try:
        rss_headlines = fetch_rss_headlines(city)
        all_headlines.extend(rss_headlines)
    except Exception as e:
        print(f"RSS Error: {e}")

    return all_headlines