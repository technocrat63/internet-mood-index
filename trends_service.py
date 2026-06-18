from pytrends.request import TrendReq

pytrends = TrendReq(hl='en-US', tz=330)
def get_city_trends(city):

    keywords = [
        f"{city} traffic",
        f"{city} weather",
        f"{city} pollution",
        f"{city} jobs",
        f"{city} festival"
    ]

    pytrends.build_payload(
        keywords,
        timeframe='now 7-d'
    )

    data = pytrends.interest_over_time()

    if data.empty:
        return {}

    trend_scores = {}

    for keyword in keywords:
        trend_scores[keyword] = int(data[keyword].iloc[-1])

    return trend_scores