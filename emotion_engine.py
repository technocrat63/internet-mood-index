def get_emotion_profile(text):

    text = text.lower()

    emotion_words ={
    "Joy": [
        "success", "growth", "record", "benefit",
        "development", "startup", "investment",
        "profit", "improvement", "achievement",
        "good", "better", "positive", "award",
        "wins", "progress", "expansion", "approved",
    ],
    "Fear": [
        "weather", "storm", "flood", "warning",
        "risk", "danger", "earthquake",
        "alert", "emergency", "crisis",
        "threat", "outbreak", "accident",
    ],
    "Anger": [
        "crime", "corruption", "protest",
        "violence", "conflict", "scam",
        "arrest", "fraud", "attack",
        "investigation", "complaint",
    ],
    "Sadness": [
        "death", "loss", "injury",
        "crisis", "unemployment",
    ],
    "Excitement": [
        "festival", "event", "launch",
        "match", "concert", "celebration",
        "tournament", "movie", "sports",
        "opening", "show", "fair",
    ],
}

    result = {}

    for emotion, keywords in emotion_words.items():

        score = 0
        reasons = []

        for keyword in keywords:

            count = text.count(keyword)

            if count > 0:

                score += count
                reasons.append(keyword)

        result[emotion] = {
            "score": score,
            "reasons": reasons
        }

    total = sum(
        x["score"]
        for x in result.values()
    )

    if total > 0:

        for emotion in result:

            result[emotion]["score"] = round(
                result[emotion]["score"] / total,
                2
            )

    return result