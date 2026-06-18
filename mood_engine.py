from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# --------------------------------------------------
# Sentiment Analyzer
# --------------------------------------------------
analyzer = SentimentIntensityAnalyzer()


# --------------------------------------------------
# News / RSS Sentiment
# --------------------------------------------------
def calculate_sentiment(text):
    """
    Returns sentiment score between -1 and +1
    """

    if not text:
        return 0

    sentiment = analyzer.polarity_scores(text)

    return sentiment["compound"]


# --------------------------------------------------
# Convert score -> mood label
# --------------------------------------------------
def get_mood(score):

    if score >= 0.2:
        return "Positive 😊", "green"

    elif score <= -0.2:
        return "Negative 😡", "red"

    else:
        return "Neutral 😐", "orange"


# --------------------------------------------------
# Google Trends Signal
# --------------------------------------------------
def calculate_trend_signal(trend_scores):

    if not trend_scores:
        return 0

    topic_weights = {
        "traffic": -0.2,
        "pollution": -0.4,
        "jobs": 0.2,
        "festival": 0.3,
        "weather": 0
    }

    signal = 0
    total_weight = 0

    for topic, weight in topic_weights.items():

        matching_keys = [
            key
            for key in trend_scores.keys()
            if topic in key.lower()
        ]

        for key in matching_keys:

            interest = trend_scores[key] / 100

            signal += interest * weight
            total_weight += abs(weight)

    if total_weight == 0:
        return 0

    return signal / total_weight


# --------------------------------------------------
# GDELT Event Signal
# --------------------------------------------------
def calculate_gdelt_signal(events):

    if not events:
        return 0

    positive_keywords = [
        "festival",
        "celebration",
        "growth",
        "development",
        "expansion",
        "sports",
        "victory",
        "launch",
        "investment",
        "opening",
        "award"
    ]

    negative_keywords = [
        "flood",
        "protest",
        "riot",
        "crime",
        "accident",
        "pollution",
        "crash",
        "conflict",
        "earthquake",
        "fire",
        "violence",
        "storm"
    ]

    score = 0

    for event in events:

        title = event.get("title", "").lower()

        for word in positive_keywords:
            if word in title:
                score += 1

        for word in negative_keywords:
            if word in title:
                score -= 1

    return score / len(events)


# --------------------------------------------------
# Final Mood Score
# --------------------------------------------------
def combine_scores(
    news_score,
    trend_score,
    gdelt_score
):
    """
    Weighted fusion of all intelligence sources

    News + RSS = 60%
    Trends     = 20%
    GDELT      = 20%
    """

    final_score = (
        0.6 * news_score
        + 0.2 * trend_score
        + 0.2 * gdelt_score
    )

    return round(final_score, 3)