def generate_explanation(city_data):

    reasons = []

    # News sentiment
    if city_data["news_score"] > 0.2:
        reasons.append(
            "Positive news sentiment dominates recent headlines."
        )

    elif city_data["news_score"] < -0.2:
        reasons.append(
            "Negative news sentiment dominates recent headlines."
        )

    else:
        reasons.append(
            "News sentiment is mostly neutral."
        )

    # Trends
    if city_data["trend_score"] > 0.2:
        reasons.append(
            "Search interest is increasing."
        )

    elif city_data["trend_score"] < -0.2:
        reasons.append(
            "Search interest is decreasing."
        )

    # GDELT
    if city_data["gdelt_score"] > 0.2:
        reasons.append(
            "Recent global event coverage is positive."
        )

    elif city_data["gdelt_score"] < -0.2:
        reasons.append(
            "Recent global event coverage is negative."
        )

    # Emotion Drivers
    top_emotions = []

    for emotion, data in city_data["emotions"].items():

        score = data.get("score", 0)

        if score > 0:

            top_emotions.append(
                (emotion, score)
            )

    top_emotions.sort(
        key=lambda x: x[1],
        reverse=True
    )

    if len(top_emotions) > 0:

        dominant = ", ".join(
            [
                emotion
                for emotion, _
                in top_emotions[:2]
            ]
        )

        reasons.append(
            f"Dominant emotions detected: {dominant}."
        )

    return reasons
def generate_natural_explanation(city_data):

    mood = city_data["mood"]

    emotions = []

    for emotion, data in city_data["emotions"].items():

        score = data.get("score", 0)

        if score > 0:

            emotions.append(
                (
                    emotion,
                    score
                )
            )

    emotions.sort(
        key=lambda x: x[1],
        reverse=True
    )

    top_emotions = [
        emotion
        for emotion, _
        in emotions[:2]
    ]

    explanation = ""

    # Mood sentence
    explanation += (
        f"This city is currently showing a "
        f"{mood.lower()} mood. "
    )

    # News sentence
    if city_data["news_score"] > 0.2:

        explanation += (
            "Recent news coverage is mostly positive. "
        )

    elif city_data["news_score"] < -0.2:

        explanation += (
            "Recent news coverage is mostly negative. "
        )

    else:

        explanation += (
            "Recent news coverage is fairly neutral. "
        )

    # Trends sentence
    if city_data["trend_score"] > 0.2:

        explanation += (
            "Public interest appears to be increasing. "
        )

    elif city_data["trend_score"] < -0.2:

        explanation += (
            "Public interest appears to be decreasing. "
        )

    # Emotion sentence
    if len(top_emotions) > 0:

        explanation += (
            "The strongest detected emotions are "
            + ", ".join(top_emotions)
            + ". "
        )

    # GDELT sentence
    if city_data["gdelt_score"] > 0.2:

        explanation += (
            "Global event coverage is largely positive."
        )

    elif city_data["gdelt_score"] < -0.2:

        explanation += (
            "Global event coverage is largely negative."
        )

    return explanation
def generate_headline_summary(city_data):

    headlines = city_data["headlines"]

    text = " ".join(headlines).lower()

    themes = []

    if any(word in text for word in ["festival", "event", "concert"]):
        themes.append("festival and event activity")

    if any(word in text for word in ["match", "cricket", "football", "sports"]):
        themes.append("sports discussions")

    if any(word in text for word in ["crime", "arrest", "fraud"]):
        themes.append("crime-related coverage")

    if any(word in text for word in ["rain", "storm", "flood", "weather"]):
        themes.append("weather-related discussions")

    if len(themes) == 0:
        return "Current headlines do not show a strong recurring theme."

    return "Recent headlines are mainly focused on " + ", ".join(themes) + "."